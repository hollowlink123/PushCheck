from pathlib import Path
import subprocess


def get_staged_files(project_path):

    try:
        result = subprocess.run(
            ["git", "diff", "--cached", "--name-only"],
            cwd=project_path,
            capture_output=True,
            text=True,
            timeout=10,
        )
    except FileNotFoundError:
        return None
    except subprocess.TimeoutExpired:
        return None

    if result.returncode != 0:
        return None
    output = result.stdout
    staged_files = output.splitlines()

    return staged_files


def inspect_repository(project_path):
    try:
        git_repository = subprocess.run(
            ["git", "rev-parse", "--show-toplevel"],
            cwd=project_path,
            capture_output=True,
            text=True,
            timeout=10,
        )
        if git_repository.returncode != 0:
            return None

        repository_root = git_repository.stdout.strip()

        branch_result = subprocess.run(
            ["git", "branch", "--show-current"],
            cwd=project_path,
            capture_output=True,
            text=True,
            timeout=10,
        )

        if branch_result.returncode != 0:
            return None
        current_branch = branch_result.stdout.strip()
        if current_branch == "":
            branch_status = "detached_HEAD"
        else:
            branch_status = "on_branch"

        repository_info = {
            "repository_root": repository_root,
            "current_branch": current_branch,
            "branch_status": branch_status,
        }
        return repository_info
    except FileNotFoundError:
        return None
    except subprocess.TimeoutExpired:
        return None


def inspect_working_tree(project_path):
    try:
        result = subprocess.run(
            ["git", "status", "--porcelain"],
            cwd=project_path,
            capture_output=True,
            text=True,
            timeout=10,
        )
    except FileNotFoundError:
        return None
    except subprocess.TimeoutExpired:
        return None
    if result.returncode != 0:
        return None

    status_lines = result.stdout.splitlines()

    staged_files = []
    unstaged_files = []
    untracked_files = []
    deleted_files = []
    renamed_files = []
    conflicted_files = []

    for line in status_lines:
        status_code = line[:2]
        file_path = line[3:]
        # Detect untracked files
        if status_code == "??":
            untracked_files.append(file_path)

        # Detect merge conflicts
        elif status_code in ("DD", "AU", "UD", "UA", "DU", "AA", "UU"):
            conflicted_files.append(file_path)

        # Detect staged and unstaged changes
        else:
            if status_code[0] != " ":
                staged_files.append(file_path)

            if status_code[1] != " ":
                unstaged_files.append(file_path)

        # DETECT DELETED FILES
        if "D" in status_code:
            deleted_files.append(file_path)

        # DETECT RENAMED FIles
        if "R" in status_code:
            renamed_files.append(file_path)

    working_tree_info = {
        "staged_files": staged_files,
        "unstaged_files": unstaged_files,
        "untracked_files": untracked_files,
        "deleted_files": deleted_files,
        "renamed_files": renamed_files,
        "conflicted_files": conflicted_files,
    }

    return working_tree_info


def inspect_outgoing_commits(project_path):

    try:
        result = subprocess.run(
            ["git", "rev-parse", "--abbrev-ref", "--symbolic-full-name", "@{u}"],
            cwd=project_path,
            capture_output=True,
            check=True,
            timeout=10,
            text=True,
        )

    except FileNotFoundError:
        return None
    except subprocess.TimeoutExpired:
        return None
    except subprocess.CalledProcessError as error:
        if "no upstream" in error.stderr:
            return {"status": "no_upstream"}
        else:
            return None
    upstream_branch = result.stdout.strip()
    # return upstream_branch
    try:
        result = subprocess.run(
            ["git", "rev-list", "--count", "@{u}..HEAD"],
            cwd=project_path,
            capture_output=True,
            text=True,
            check=True,
            timeout=10,
        )

    except FileNotFoundError:
        return None
    except subprocess.TimeoutExpired:
        return None
    except subprocess.CalledProcessError:
        return None

    cleaned_output = result.stdout.strip()
    outgoing_count = int(cleaned_output)

    try:
        result = subprocess.run(
            ["git", "diff", "--name-only", "@{u}..HEAD"],
            cwd=project_path,
            capture_output=True,
            check=True,
            text=True,
            timeout=10,
        )

    except FileNotFoundError:
        return None
    except subprocess.TimeoutExpired:
        return None
    except subprocess.CalledProcessError:
        return None

    changed_files = result.stdout.splitlines()

    return {
        "upstream_branch": upstream_branch,
        "outgoing_commit_count": outgoing_count,
        "outgoing_changed_files": changed_files,
    }
