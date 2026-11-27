def get_staged_files(project_path):
    import subprocess

    try:
        result = subprocess.run(
            ["git", "diff", "--cached", "--name-only"],
            cwd=project_path,
            capture_output=True,
            text=True,
            timeout=10
        )
    except FileNotFoundError:
        return []
    except subprocess.TimeoutExpired:
        return []

    if result.returncode != 0:
        return []
    output = result.stdout
    staged_files = output.splitlines()

    return staged_files









