from pushcheck.git_checks import get_staged_files
import subprocess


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
