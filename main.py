import os
import sys
from argparse import ArgumentParser
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.run_python_file import schema_run_python_file
from functions.write_file import schema_write_file
from functions.call_function import call_function

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""
available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_run_python_file,
        schema_write_file,
    ]
)

parser = ArgumentParser(prog="pyagent")
parser.add_argument("prompt")
parser.add_argument("-v", "--verbose", action="store_true")
args = parser.parse_args()

client = genai.Client(api_key=api_key)
if args.prompt is None or len(args.prompt) == 0:
    print("Error: prompt required")
    sys.exit(1)
prompt = args.prompt
messages = [types.Content(role="user", parts=[types.Part(text=prompt)])]
for _ in range(0, 20):
    response = client.models.generate_content(
        model="gemini-2.0-flash-001",
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions], system_instruction=system_prompt
        ),
    )

    for candidate in response.candidates:
        messages.append(candidate.content)

    if args.verbose:
        print(f"User prompt: {prompt}")
    if response.function_calls and len(response.function_calls) > 0:
        for function_call_part in response.function_calls:
            try:
                function_response = call_function(
                    function_call_part, verbose=args.verbose
                )
                messages.append(
                    types.Content(role="user", parts=function_response.parts)
                )
                if args.verbose:
                    print(f"-> {function_response.parts[0].function_response.response}")
            except Exception as e:
                messages.append(
                    types.Content(role="user", parts=[types.Part(text=f"{e}")])
                )
    else:
        print(response.text)
        break
    if args.verbose:
        token_count = response.usage_metadata.prompt_token_count
        response_count = response.usage_metadata.candidates_token_count
        print(f"Prompt tokens: {token_count}\nResponse tokens: {response_count}")
