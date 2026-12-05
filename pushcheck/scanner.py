import os
from pathlib import Path


def scan_project(project_path):
    files = []
    folders_to_skip = [".git", "node_modules", "__pycache__", ".venv", "dist", "build"]
    for root, dirs, filenames in os.walk(project_path):
        for directory in dirs.copy():
            if directory in folders_to_skip:
                dirs.remove(directory)

        for filename in filenames:
            file_path = Path(root) / filename
            files.append(file_path)

    return files
