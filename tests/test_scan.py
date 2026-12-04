from pushcheck import scan_project


def test_scan_project(tmp_path):
    (tmp_path / "file1.txt").write_text("hello")
    (tmp_path / "file2.txt").write_text("hello")

    returned_list = scan_project(tmp_path)

    assert len(returned_list) == 2


def test_scan_project_skips_git(tmp_path):
    git_dir = tmp_path / ".git"
    git_dir.mkdir()

    git_file = git_dir / "config"
    git_file.write_text("test")

    normal_file = tmp_path / "app.py"
    normal_file.write_text("hello")

    returned_list = scan_project(tmp_path)

    assert normal_file in returned_list
    assert git_file not in returned_list
