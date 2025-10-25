import os


def is_target_path_outside_parent_path(
    parent_path: str, target_path: str, must_exist=True
):
    path = os.path.join(parent_path, target_path)
    target = os.path.abspath(path)
    parent = os.path.abspath(parent_path)
    does_not_share_commonpath = os.path.commonpath([parent, target]) != parent
    if not must_exist:
        return does_not_share_commonpath
    return os.path.exists(path) is False or does_not_share_commonpath
