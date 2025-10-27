from .file_utils import is_target_path_outside_parent_path
import os
import subprocess
from google.genai import types


def run_python_file(working_directory: str, file_path: str, args=[]):
    full_file_path = os.path.join(working_directory, file_path)
    if is_target_path_outside_parent_path(
        working_directory, file_path, must_exist=False
    ):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if os.path.exists(full_file_path) is not True:
        return f'Error: File "{file_path}" not found.'
    if not full_file_path.endswith("py"):
        return f'Error: "{file_path}" is not a Python file.'
    try:
        output = subprocess.run(
            ["uv", "run", file_path, *args],
            timeout=60,
            capture_output=True,
            cwd=working_directory,
        )
        if output.returncode != 0:
            return f"Process exited with code {output.returncode}"
        if output.stdout is None and output.stderr is None:
            return "No output produced."
        return f"STDOUT: {output.stdout}\nSTDERR: {output.stderr}"
    except Exception as e:
        return f"Error: executing Python file: {e}"


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs python script at the provided file path, constrained to the working directory. Optional list of arguments can be provided",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path to the python file to run, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                default=[],
                description="An optional array of arguements to pass to the script.",
                items=types.Schema(
                    type=types.Type.STRING, description="Positional arguments"
                ),
            ),
        },
    ),
)
