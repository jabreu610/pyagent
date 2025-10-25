import os


def is_target_path_outside_parent_path(parent_path: str, target_path: str):
    path = os.path.join(parent_path, target_path)
    target = os.path.abspath(path)
    parent = os.path.abspath(parent_path)
    return (
        os.path.exists(path) is False or os.path.commonpath([parent, target]) != parent
    )
