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


def test_scan_project_skips_generated_folders(tmp_path):
    normal_folder = tmp_path / "src"
    normal_folder.mkdir()

    normal_file = normal_folder / "app.py"
    normal_file.write_text("hello")

    generated_folder = tmp_path / "node_modules"
    generated_folder.mkdir()

    generated_file = generated_folder / "package.js"
    generated_file.write_text("hi")

    returned_list = scan_project(tmp_path)

    assert normal_file in returned_list
    assert generated_file not in returned_list
