import os
from .file_utils import is_target_path_outside_parent_path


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
