from pushcheck import validate_project_path


def test_valid_folder(tmp_path):
    result = validate_project_path(tmp_path)
    assert result == True
