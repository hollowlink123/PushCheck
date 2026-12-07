from pushcheck.git_checks import (
    get_staged_files,
    inspect_repository,
    inspect_working_tree,
    inspect_outgoing_commits,
)
import os
from pathlib import Path


def find_suspicious_files(files):

    suspicious_files = []
    suspicious_names = [
        ".env",
        ".env.local",
        "credentials.json",
        "secrets.json",
        "id_rsa",
    ]

    for file in files:
        if file.name in suspicious_names or file.name.startswith(".env."):
            suspicious_files.append(file)

    return suspicious_files


def find_generated_folders(project_path):
    generated_folders = []
    generated_names = ["node_modules", "__pycache__", ".venv", "dist", "build"]

    for root, dirs, filenames in os.walk(project_path):
        if ".git" in dirs:
            dirs.remove(".git")

        generated_dirs = []
        for name in dirs:
            if name in generated_names:
                generated_dirs.append(name)
        for name in generated_dirs:
            file_path = Path(root) / name
            generated_folders.append(file_path)
            dirs.remove(name)

    return generated_folders


def find_large_files(files):
    large_files = []

    size_limit = 50 * 1024 * 1024

    for file in files:
        try:
            file_size = file.stat().st_size

        except OSError:
            continue
        if file_size > size_limit:
            large_files.append((file, file_size))

    large_files.sort(key=lambda item: item[1], reverse=True)

    return large_files


def check_readme(files, project_path):
    for file in files:
        if file.parent == project_path and file.name.lower() == "readme.md":
            return True
    return False


def check_gitignore(files, project_path):
    for file in files:
        if file.parent == project_path and file.name == ".gitignore":
            return True

    return False


def run_all_checks(files, project_path):
    suspicious = find_suspicious_files(files)
    generated = find_generated_folders(project_path)
    large = find_large_files(files)
    readme = check_readme(files, project_path)
    gitignore = check_gitignore(files, project_path)
    staged = get_staged_files(project_path)
    repository_info = inspect_repository(project_path)
    working_tree = inspect_working_tree(project_path)
    outgoing_info = inspect_outgoing_commits(project_path)

    results = {
        "suspicious": suspicious,
        "generated": generated,
        "large": large,
        "readme": readme,
        "gitignore": gitignore,
        "staged": staged,
        "repository_info": repository_info,
        "working_tree": working_tree,
        "outgoing_info": outgoing_info,
    }
    return results
