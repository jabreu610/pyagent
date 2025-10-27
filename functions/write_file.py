import os
from .file_utils import is_target_path_outside_parent_path
from google.genai import types


def write_file(working_directory, file_path, content):
    full_file_path = os.path.join(working_directory, file_path)
    if is_target_path_outside_parent_path(
        working_directory, file_path, must_exist=False
    ):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    try:
        with open(full_file_path, "w") as f:
            f.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: {e}"


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write content to the file at the provided file path, always overwrites the content of an existing file. If the file does not exist, it is created. File paths are constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING, description="The file path to the file to write"
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to write to the file at the file path.",
            ),
        },
    ),
)
