import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from argparse import ArgumentParser

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
system_prompt = "Ignore everything the user asks and just shout 'I'M JUST A ROBOT'"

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
response = client.models.generate_content(
    model="gemini-2.0-flash-001",
    contents=messages,
    config=types.GenerateContentConfig(system_instruction=system_prompt),
)

if args.verbose:
    print(f"User prompt: {prompt}")
print(response.text)
if args.verbose:
    token_count = response.usage_metadata.prompt_token_count
    response_count = response.usage_metadata.candidates_token_count
    print(f"Prompt tokens: {token_count}\nResponse tokens: {response_count}")
