from pathlib import Path


# scan the project recursively and collect files
def scan_project(project_path):
    files = []

    for item in project_path.rglob("*"):
        if item.is_file():
            files.append(item)

    return files
