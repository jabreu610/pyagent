import os
from .file_utils import is_target_path_outside_parent_path


MAX_CHARS = 10000


def get_file_content(current_directory, file_path):
    full_file_path = os.path.join(current_directory, file_path)
    if is_target_path_outside_parent_path(current_directory, file_path):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if os.path.isfile(full_file_path) is False:
        return f'Error: File not found or is not a regular file: "{file_path}"'

    try:
        with open(full_file_path, "r") as f:
            file_content_string = f.read(MAX_CHARS)
            if len(file_content_string) == MAX_CHARS:
                file_content_string += (
                    f'[...File "{file_path}" truncated at 10000 characters]'
                )
            return file_content_string
    except Exception as e:
        return f"Error: {e}"
