import os


def get_files_info(working_directory, directory="."):
    path = os.path.join(working_directory, directory)
    target_path = os.path.abspath(path)
    parent_path = os.path.abspath(working_directory)
    if (
        os.path.exists(path) is False
        or os.path.commonpath([parent_path, target_path]) != parent_path
    ):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if os.path.isdir(path) is False:
        return f'Error: "{directory}" is not a directory'
    contents = os.listdir(path)
    out = []
    for filename in contents:
        full_path = os.path.join(path, filename)
        is_dir = os.path.isdir(full_path)
        stats = os.stat(full_path)
        file_size = stats.st_size
        out.append(f"- {filename}: file_size={file_size} bytes, is_dir={is_dir}")
    return "\n".join(out)
