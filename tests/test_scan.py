from pushcheck import scan_project


def test_scan_project(tmp_path):
    (tmp_path / "file1.txt").write_text("hello")
    (tmp_path / "file2.txt").write_text("hello")

    returned_list = scan_project(tmp_path)

    assert len(returned_list) == 2
