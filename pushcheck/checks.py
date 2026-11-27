
from pushcheck.git_checks import get_staged_files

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
        if file.name in suspicious_names:
            suspicious_files.append(file)

    return suspicious_files


def find_generated_folders(project_path):
    generated_folders = []
    generated_names = ["node_modules", "__pycache__", ".venv", "dist", "build"]

    for item in project_path.rglob("*"):
        if item.is_dir():
            if item.name in generated_names:
                generated_folders.append(item)

    return generated_folders


def find_large_files(files):
    large_files = []

    size_limit = 50 * 1024 * 1024

    for file in files:
        file_size = file.stat().st_size

        if file_size > size_limit:
            large_files.append(file)

    return large_files


def check_readme(files):
    for file in files:
        if file.name.lower() == "readme.md":
            return True
    return False


def check_gitignore(files):
    for file in files:
        if file.name == ".gitignore":
            return True

    return False


def run_all_checks(files, project_path):
    suspicious = find_suspicious_files(files)
    generated = find_generated_folders(project_path)
    large = find_large_files(files)
    readme = check_readme(files)
    gitignore = check_gitignore(files)
    staged = get_staged_files(project_path)

    results = {
        "suspicious": suspicious,
        "generated": generated,
        "large": large,
        "readme": readme,
        "gitignore": gitignore,
        "staged":staged
    }
    return results



