from pushcheck import find_suspicious_files


def test_find_suspicious_files(tmp_path):
    env_file = tmp_path / ".env"
    env_file.write_text("secret")

    normal_file = tmp_path / "notes.txt"
    normal_file.write_text("hello")

    files = [env_file, normal_file]

    suspicious = find_suspicious_files(files)

    assert len(suspicious) == 1
    assert env_file in suspicious


from pushcheck import find_generated_folders


def test_find_generated_folders(tmp_path):
    generated_folders = tmp_path / "__pycache__"
    generated_folders.mkdir()
    normal_folder = tmp_path / "myproject"
    normal_folder.mkdir()

    results = find_generated_folders(tmp_path)

    assert len(results) == 1
    assert generated_folders in results


from pushcheck import find_large_files


def test_find_large_files(tmp_path):

    large_files = tmp_path / "large_file.bin"
    small_files = tmp_path / "small_file.txt"

    large_files.write_bytes(b"0" * (51 * 1024 * 1024))
    small_files.write_text("hello")

    files = [large_files, small_files]

    large_file = find_large_files(files)

    assert len(large_file) == 1
    assert large_files in large_file


from pushcheck import check_readme


def test_check_readme(tmp_path):
    readme_file = tmp_path / "readme.md"
    readme_file.write_text("Project description")

    files = [readme_file]
    result = check_readme(files)

    assert result is True


from pushcheck import check_gitignore


def test_check_gitignore(tmp_path):
    gitignore_file = tmp_path / ".gitignore"
    gitignore_file.write_text("Project description")

    files = [gitignore_file]
    result = check_gitignore(files)

    assert result is True


from pushcheck import run_all_checks


def test_run_all_checks(tmp_path):
    readme_file = tmp_path / "readme.md"
    readme_file.write_text("hi")

    gitignore_file = tmp_path / ".gitignore"
    gitignore_file.write_text("ho")

    files = [readme_file, gitignore_file]
    results = run_all_checks(files, tmp_path)

    assert results["suspicious"] == []
    assert results["generated"] == []
    assert results["large"] == []
    assert results["readme"] == True
    assert results["gitignore"] == True


from pushcheck import print_report


def test_print_report(tmp_path, capsys):
    results = {
        "suspicious": [],
        "generated": [],
        "large": [],
        "readme": True,
        "gitignore": True,
        "staged":[]
    }

    print_report(results)

    captured = capsys.readouterr()
    output = captured.out

    assert "README.md found" in output
    assert ".gitignore found" in output
    assert "Suspicious files" in output


def test_cheeck_readme_missing(tmp_path):
    files = []
    result = check_readme(files)
    assert result == False


def test_check_gitignore_missing(tmp_path):
    files = []
    result = check_gitignore(files)
    assert result == False
