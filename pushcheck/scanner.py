import os
from pathlib import Path


def scan_project(project_path):
    files = []

    for root, dirs, filenames in os.walk(project_path):
        if ".git" in dirs:
            dirs.remove(".git")

        for filename in filenames:
            file_path = Path(root) / filename
            files.append(file_path)

    return files
