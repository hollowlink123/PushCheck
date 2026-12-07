from pushcheck.git_checks import get_staged_files
import subprocess
from pushcheck.git_checks import (
    get_staged_files,
    inspect_repository,
    inspect_working_tree,
    inspect_outgoing_commits,
)
from pathlib import Path


def test_non_git_returns_empty_list(tmp_path):
    result = get_staged_files(tmp_path)
    assert result == []


def test_staged_file_is_returned(tmp_path):

    subprocess.run(
        ["git", "init"],
        cwd=tmp_path,
        check=True,
    )
    file_path = tmp_path / "example.txt"
    file_path.write_text("hello")

    subprocess.run(
        ["git", "add", "example.txt"],
        cwd=tmp_path,
        capture_output=True,
        check=True,
    )

    result = get_staged_files(tmp_path)
    assert "example.txt" in result


def test_timeout_returns_empty_list(tmp_path, monkeypatch):
    def fake_run(*args, **kwargs):

        raise subprocess.TimeoutExpired(cmd=args[0], timeout=10)

    monkeypatch.setattr(subprocess, "run", fake_run)
    result = get_staged_files(tmp_path)
    assert result == []


def test_inspect_repository_with_valid_git_repo(tmp_path):
    subprocess.run(["git", "init"], cwd=tmp_path, check=True)

    subprocess.run(["git", "switch", "-c", "test-branch"], cwd=tmp_path, check=True)

    result = inspect_repository(tmp_path)
    assert Path(result["repository_root"]) == tmp_path
    assert result["current_branch"] == "test-branch"


def test_inspect_repository_with_non_git_directry(tmp_path):
    result = inspect_repository(tmp_path)

    assert result is None


def test_inspect_repository_git_not_found(tmp_path, monkeypatch):
    def fake_run(*args, **kwargs):
        raise FileNotFoundError

    monkeypatch.setattr(subprocess, "run", fake_run)
    result = inspect_repository(tmp_path)
    assert result is None


def test_inspect_repository_timeout(tmp_path, monkeypatch):
    def fake_run(*args, **kwargs):
        raise subprocess.TimeoutExpired("git", 10)

    monkeypatch.setattr(subprocess, "run", fake_run)
    result = inspect_repository(tmp_path)
    assert result is None


def test_inspect_repository_detached_head(tmp_path):
    repo_dir = tmp_path / "my_git_repo"
    repo_dir.mkdir()

    subprocess.run(["git", "init"], cwd=repo_dir, check=True)
    test_file = repo_dir / "sample.txt"
    test_file.write_text("test_file")

    subprocess.run(["git", "add", "sample.txt"], cwd=repo_dir, check=True)

    subprocess.run(
        [
            "git",
            "-c",
            "user.name=Test User",
            "-c",
            "user.email=test@example.com",
            "commit",
            "-m",
            "Initial commit",
        ],
        cwd=repo_dir,
        check=True,
    )

    result = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=repo_dir,
        text=True,
        capture_output=True,
        check=True,
    )
    commit_id = result.stdout.strip()

    subprocess.run(["git", "checkout", commit_id], cwd=repo_dir, check=True)

    result = inspect_repository(repo_dir)
    assert result is not None
    assert result["branch_status"] == "detached_HEAD"
    assert result["current_branch"] == ""


def test_inspect_working_tree_clean_repository(tmp_path):
    repo_dir = tmp_path / "my_git_repo"
    repo_dir.mkdir()

    subprocess.run(["git", "init"], cwd=repo_dir, check=True)

    result = inspect_working_tree(repo_dir)

    assert result is not None
    assert result["staged_files"] == []
    assert result["unstaged_files"] == []
    assert result["untracked_files"] == []
    assert result["deleted_files"] == []
    assert result["renamed_files"] == []
    assert result["conflicted_files"] == []


def test_inspect_working_tree_untracked_file(tmp_path):
    repo_dir = tmp_path / "my_git_repo"
    repo_dir.mkdir()

    subprocess.run(["git", "init"], cwd=repo_dir, check=True)

    new_file = repo_dir / "new_file.py"
    new_file.write_text("new_file")

    result = inspect_working_tree(repo_dir)

    assert result is not None
    assert "new_file.py" in result["untracked_files"]
    assert result["deleted_files"] == []
    assert result["renamed_files"] == []
    assert result["conflicted_files"] == []
    assert result["staged_files"] == []
    assert result["unstaged_files"] == []


def test_inspect_working_tree_staged_file(tmp_path):
    repo_dir = tmp_path / "my_git_repo"
    repo_dir.mkdir()

    subprocess.run(["git", "init"], cwd=repo_dir, check=True)
    sample_file = repo_dir / "sample.txt"
    sample_file.write_text("this is a test file")
    subprocess.run(["git", "add", "sample.txt"], cwd=repo_dir, check=True)

    result = inspect_working_tree(repo_dir)
    assert result is not None
    assert "sample.txt" in result["staged_files"]
    assert result["deleted_files"] == []
    assert result["renamed_files"] == []
    assert result["conflicted_files"] == []
    assert result["unstaged_files"] == []
    assert result["untracked_files"] == []


def test_inspect_working_tree_unstaged_file(tmp_path):
    repo_dir = tmp_path / "my_git_repo"
    repo_dir.mkdir()

    subprocess.run(["git", "init"], cwd=repo_dir, check=True)
    sample_file = repo_dir / "sample.txt"
    sample_file.write_text("this is a test file")

    subprocess.run(["git", "add", "sample.txt"], cwd=repo_dir, check=True)

    subprocess.run(
        [
            "git",
            "-c",
            "user.name=Test User",
            "-c",
            "user.email=test@example.com",
            "commit",
            "-m",
            "Initial commit",
        ],
        cwd=repo_dir,
        check=True,
    )

    sample_file.write_text("this is a updated test file")

    result = inspect_working_tree(repo_dir)

    assert result is not None
    assert "sample.txt" in result["unstaged_files"]
    assert result["deleted_files"] == []
    assert result["renamed_files"] == []
    assert result["conflicted_files"] == []
    assert result["staged_files"] == []
    assert result["untracked_files"] == []


def test_inspect_working_tree_deleted_file(tmp_path):
    repo_dir = tmp_path / "my_git_repo"
    repo_dir.mkdir()

    subprocess.run(["git", "init"], cwd=repo_dir, check=True)
    sample_file = repo_dir / "sample.txt"
    sample_file.write_text("this is a test file")

    subprocess.run(["git", "add", "sample.txt"], cwd=repo_dir, check=True)
    subprocess.run(
        [
            "git",
            "-c",
            "user.name=Test User",
            "-c",
            "user.email=test@example.com",
            "commit",
            "-m",
            "Initial commit",
        ],
        cwd=repo_dir,
        check=True,
    )

    sample_file.unlink()
    result = inspect_working_tree(repo_dir)

    assert result is not None
    assert "sample.txt" in result["deleted_files"]
    assert "sample.txt" in result["unstaged_files"]
    assert result["renamed_files"] == []
    assert result["conflicted_files"] == []
    assert result["staged_files"] == []
    assert result["untracked_files"] == []


def test_inspect_working_tree_renamed_file(tmp_path):
    repo_dir = tmp_path / "my_git_repo"
    repo_dir.mkdir()

    subprocess.run(["git", "init"], cwd=repo_dir, check=True)
    sample_file = repo_dir / "sample.txt"
    sample_file.write_text("newchage")

    subprocess.run(["git", "add", "sample.txt"], cwd=repo_dir, check=True)

    subprocess.run(
        [
            "git",
            "-c",
            "user.name=Test User",
            "-c",
            "user.email=test@example.com",
            "commit",
            "-m",
            "initial commit",
        ],
        cwd=repo_dir,
        check=True,
    )

    renamed_file = repo_dir / "rename.txt"
    sample_file.rename(renamed_file)

    subprocess.run(["git", "add", "--all"], cwd=repo_dir, check=True)

    result = inspect_working_tree(repo_dir)

    assert result is not None
    assert result["renamed_files"] == ["sample.txt -> rename.txt"]
    assert result["staged_files"] == ["sample.txt -> rename.txt"]
    assert result["unstaged_files"] == []
    assert result["conflicted_files"] == []
    assert result["deleted_files"] == []
    assert result["untracked_files"] == []


def test_inspect_working_tree_merge_conflict(tmp_path):
    repo_dir = tmp_path / "my_git_repo"
    repo_dir.mkdir()

    subprocess.run(["git", "init"], cwd=repo_dir, check=True)
    subprocess.run(["git", "branch", "-M", "main"], cwd=repo_dir, check=True)
    conflict_file = repo_dir / "conflict.txt"
    conflict_file.write_text("newchage")

    subprocess.run(["git", "add", "conflict.txt"], cwd=repo_dir, check=True)
    subprocess.run(
        [
            "git",
            "-c",
            "user.name=Test User",
            "-c",
            "user.email=test@example.com",
            "commit",
            "-m",
            "initial commit",
        ],
        cwd=repo_dir,
        check=True,
    )

    subprocess.run(["git", "switch", "-c", "feature"], cwd=repo_dir, check=True)
    conflict_file.write_text("feature change")

    subprocess.run(["git", "add", "conflict.txt"], cwd=repo_dir, check=True)

    subprocess.run(
        [
            "git",
            "-c",
            "user.name=Test User",
            "-c",
            "user.email=test@example.com",
            "commit",
            "-m",
            "initial commit",
        ],
        cwd=repo_dir,
        check=True,
    )

    subprocess.run(["git", "switch", "main"], cwd=repo_dir, check=True)

    conflict_file.write_text("main change")

    subprocess.run(["git", "add", "conflict.txt"], cwd=repo_dir, check=True)

    subprocess.run(
        [
            "git",
            "-c",
            "user.name=Test User",
            "-c",
            "user.email=test@example.com",
            "commit",
            "-m",
            "main chage",
        ],
        cwd=repo_dir,
        check=True,
    )

    merge_result = subprocess.run(
        ["git", "merge", "feature"],
        cwd=repo_dir,
        capture_output=True,
        text=True,
        check=False,
    )

    assert merge_result.returncode != 0

    result = inspect_working_tree(repo_dir)
    assert result is not None
    assert "conflict.txt" in result["conflicted_files"]
    assert result["staged_files"] == []
    assert result["unstaged_files"] == []
    assert result["untracked_files"] == []
    assert result["deleted_files"] == []
    assert result["renamed_files"] == []


# def test_outgoing_commits_with_upstream(tmp_path):
#     repo_dir = tmp_path / "my_git_repo"
#     repo_dir.mkdir()

#     subprocess.run(["git", "init", "-b", "main"], cwd=repo_dir, check=True)

#     sample_file = repo_dir / "sample.txt"
#     sample_file.write_text("a new file")

#     subprocess.run(["git", "add", "sample.txt"], cwd=repo_dir, check=True)

#     subprocess.run(
#         [
#             "git",
#             "-c",
#             "user.name=Test User",
#             "-c",
#             "user.email=test@example.com",
#             "commit",
#             "-m",
#             "main chage",
#         ],
#         cwd=repo_dir,
#         check=True,
#     )

#     remote_dir = tmp_path / "remote_repo.git"
#     remote_dir.mkdir()

#     subprocess.run(["git", "init", "--bare"], cwd=remote_dir, check=True)

#     subprocess.run(
#         ["git", "remote", "add", "origin", str(remote_dir)], cwd=repo_dir, check=True
#     )
#     subprocess.run(["git", "push", "-u", "origin", "main"], cwd=repo_dir, check=True)

#     result = inspect_outgoing_commits(repo_dir)

#     assert result is not None
#     assert result == {"upstream_branch": "origin/main", "outgoing_commit_count": 0, "outgoing_changed_files": []}


def test_outgoing_commits_without_upstream(tmp_path):
    repo_dir = tmp_path / "local_repo"
    repo_dir.mkdir()

    subprocess.run(["git", "init", "-b", "main"], cwd=repo_dir, check=True)

    sample_file = repo_dir / "sample.txt"
    sample_file.write_text("newfile")

    subprocess.run(["git", "add", "sample.txt"], cwd=repo_dir, check=True)
    subprocess.run(
        [
            "git",
            "-c",
            "user.name=Test User",
            "-c",
            "user.email=test@example.com",
            "commit",
            "-m",
            "Initial commit",
        ],
        cwd=repo_dir,
        check=True,
    )

    result = inspect_outgoing_commits(repo_dir)
    assert isinstance(result, dict)
    assert result["status"] == "no_upstream"


def test_outgoing_commits_with_upstream(tmp_path):
    repo_dir = tmp_path / "my_git_repo"
    repo_dir.mkdir()

    subprocess.run(["git", "init", "-b", "main"], cwd=repo_dir, check=True)

    sample_file = repo_dir / "sample.txt"
    sample_file.write_text("a new file")

    subprocess.run(["git", "add", "sample.txt"], cwd=repo_dir, check=True)

    subprocess.run(
        [
            "git",
            "-c",
            "user.name=Test User",
            "-c",
            "user.email=test@example.com",
            "commit",
            "-m",
            "main chage",
        ],
        cwd=repo_dir,
        check=True,
    )

    remote_dir = tmp_path / "remote_repo.git"
    remote_dir.mkdir()

    subprocess.run(["git", "init", "--bare"], cwd=remote_dir, check=True)

    subprocess.run(
        ["git", "remote", "add", "origin", str(remote_dir)], cwd=repo_dir, check=True
    )
    subprocess.run(["git", "push", "-u", "origin", "main"], cwd=repo_dir, check=True)

    result = inspect_outgoing_commits(repo_dir)

    assert result is not None
    assert result == {
        "upstream_branch": "origin/main",
        "outgoing_commit_count": 0,
        "outgoing_changed_files": [],
    }


def test_outgoing_commits_with_unpushed_commit(tmp_path):
    repo_dir = tmp_path / "my_git_repo"
    repo_dir.mkdir()

    subprocess.run(["git", "init", "-b", "main"], cwd=repo_dir, check=True)

    sample_file = repo_dir / "sample.txt"
    sample_file.write_text("a new file")

    subprocess.run(["git", "add", "sample.txt"], cwd=repo_dir, check=True)

    subprocess.run(
        [
            "git",
            "-c",
            "user.name=Test User",
            "-c",
            "user.email=test@example.com",
            "commit",
            "-m",
            "main chage",
        ],
        cwd=repo_dir,
        check=True,
    )

    remote_dir = tmp_path / "remote_repo.git"
    remote_dir.mkdir()

    subprocess.run(["git", "init", "--bare"], cwd=remote_dir, check=True)

    subprocess.run(
        ["git", "remote", "add", "origin", str(remote_dir)], cwd=repo_dir, check=True
    )
    subprocess.run(["git", "push", "-u", "origin", "main"], cwd=repo_dir, check=True)
    second_file = repo_dir / "second.txt"
    second_file.write_text("another change")
    subprocess.run(["git", "add", "second.txt"], cwd=repo_dir, check=True)

    subprocess.run(
        [
            "git",
            "-c",
            "user.name=Test User",
            "-c",
            "user.email=test@example.com",
            "commit",
            "-m",
            "Add second file",
        ],
        cwd=repo_dir,
        check=True,
    )

    result = inspect_outgoing_commits(repo_dir)

    assert result is not None
    assert result == {
        "upstream_branch": "origin/main",
        "outgoing_commit_count": 1,
        "outgoing_changed_files": ["second.txt"],
    }
