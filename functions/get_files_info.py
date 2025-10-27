import os
from .file_utils import is_target_path_outside_parent_path
from google.genai import types


def get_files_info(working_directory: str, directory: str = "."):
    path = os.path.join(working_directory, directory)
    if is_target_path_outside_parent_path(working_directory, directory):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if os.path.isdir(path) is False:
        return f'Error: "{directory}" is not a directory'
    contents = os.listdir(path)
    out: list[str] = []
    for filename in contents:
        full_path = os.path.join(path, filename)
        is_dir = os.path.isdir(full_path)
        stats = os.stat(full_path)
        file_size = stats.st_size
        out.append(f"- {filename}: file_size={file_size} bytes, is_dir={is_dir}")
    return "\n".join(out)


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)
