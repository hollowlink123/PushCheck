from pushcheck import find_suspicious_files
from unittest.mock import Mock


def test_find_suspicious_files(tmp_path):
    env_file = tmp_path / ".env"
    env_file.write_text("secret")

    normal_file = tmp_path / "notes.txt"
    normal_file.write_text("hello")

    files = [env_file, normal_file]

    suspicious = find_suspicious_files(files)

    assert len(suspicious) == 1
    assert env_file in suspicious

    production_env_file = tmp_path / ".env.production"
    production_env_file.write_text("env file")
    files = [production_env_file]

    suspicious = find_suspicious_files(files)

    assert len(suspicious) == 1
    assert production_env_file in suspicious

    credentional_file = tmp_path / "credentials.json"
    credentional_file.write_text("creditonal file")
    files = [credentional_file]

    suspicious = find_suspicious_files(files)
    assert len(suspicious) == 1
    assert credentional_file in suspicious


def test_find_secrets_file(tmp_path):
    secrets_file = tmp_path / "secrets.json"
    secrets_file.write_text("this is sceret file")
    files = [secrets_file]

    suspicious = find_suspicious_files(files)

    assert len(suspicious) == 1
    assert secrets_file in suspicious


def test_find_id_rsa_file(tmp_path):
    id_rsa_file = tmp_path / "id_rsa"
    id_rsa_file.write_text("id_rsa_file")

    files = [id_rsa_file]

    suspicious = find_suspicious_files(files)

    assert len(suspicious) == 1
    assert id_rsa_file in suspicious


from pushcheck import find_generated_folders


def test_find_generated_folders(tmp_path):
    generated_folders = tmp_path / "__pycache__"
    generated_folders.mkdir()
    normal_folder = tmp_path / "myproject"
    normal_folder.mkdir()

    results = find_generated_folders(tmp_path)

    assert len(results) == 1
    assert generated_folders in results


def test_find_generated_folders_skips_contents(tmp_path):
    generated_folders = tmp_path / "node_modules"
    generated_folders.mkdir()

    nested_folder = generated_folders / "__pycache__"
    nested_folder.mkdir()

    results = find_generated_folders(tmp_path)

    assert len(results) == 1
    assert generated_folders in results
    assert nested_folder not in results


from pushcheck import find_large_files


def test_find_large_files(tmp_path):

    large_files = tmp_path / "large_file.bin"
    small_files = tmp_path / "small_file.txt"

    large_files.write_bytes(b"0" * (51 * 1024 * 1024))
    small_files.write_text("hello")

    medium_files = tmp_path / "medium_file.bin"
    biggest_files = tmp_path / "biggest_file.bin"

    medium_files.write_bytes(b"0" * (80 * 1024 * 1024))
    biggest_files.write_bytes(b"0" * (100 * 1024 * 1024))

    files = [large_files, small_files, medium_files, biggest_files]

    large_file = find_large_files(files)

    assert len(large_file) == 3
    assert large_file[0][0] == biggest_files
    assert large_file[1][0] == medium_files
    assert large_file[2][0] == large_files

    assert large_file[0][1] == 100 * 1024 * 1024
    assert large_file[1][1] == 80 * 1024 * 1024
    assert large_file[2][1] == 51 * 1024 * 1024

    # assert large_files in large_file


def test_find_large_files_skips_inaccessible_file(tmp_path):
    inaccessible_file = Mock()
    inaccessible_file.stat.side_effect = OSError
    normal_file = tmp_path / "normal_file.bin"
    normal_file.write_bytes(b"0" * (100 * 1024 * 1024))
    files = [inaccessible_file, normal_file]

    large_files = find_large_files(files)
    assert len(large_files) == 1
    assert large_files[0][0] == normal_file


from pushcheck import check_readme


def test_check_readme(tmp_path):
    readme_file = tmp_path / "readme.md"
    readme_file.write_text("Project description")

    files = [readme_file]
    result = check_readme(files, tmp_path)

    assert result is True


from pushcheck import check_gitignore


def test_check_gitignore(tmp_path):
    gitignore_file = tmp_path / ".gitignore"
    gitignore_file.write_text("Project description")

    files = [gitignore_file]
    result = check_gitignore(files, tmp_path)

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
    large_file = tmp_path / "large_file.bin"
    large_file.write_bytes(b"0" * (51 * 1024 * 1024))
    results = {
        "suspicious": [],
        "generated": [],
        "large": [(large_file, large_file.stat().st_size)],
        "readme": True,
        "gitignore": True,
        "staged": [],
        "repository_info": None,
        "outgoing_info": None,
        "working_tree": None,
    }

    print_report(results)

    captured = capsys.readouterr()
    output = captured.out

    assert "README.md found" in output
    assert ".gitignore found" in output
    assert "Suspicious files" in output
    assert "large_file.bin" in output
    assert "MB" in output
    assert "Working-tree information is unavailable" in output


def test_print_report_no_upstream(capsys):
    results = {
        "suspicious": [],
        "generated": [],
        "large": [],
        "readme": True,
        "gitignore": True,
        "staged": [],
        "repository_info": None,
        "outgoing_info": {"status": "no_upstream"},
        "working_tree": {
            "unstaged_files": [],
            "untracked_files": [],
            "deleted_files": [],
            "renamed_files": [],
            "conflicted_files": [],
        },
    }

    print_report(results)
    captured = capsys.readouterr()
    output = captured.out

    assert "No upstream branch configured" in output
    assert "Total warnings: 1" in output


def test_check_readme_missing(tmp_path):
    files = []
    result = check_readme(files, tmp_path)
    assert result == False


def test_check_gitignore_missing(tmp_path):
    files = []
    result = check_gitignore(files, tmp_path)
    assert result == False


def test_check_readme_ignores_nested_readme(tmp_path):
    docs_dir = tmp_path / "docs"
    docs_dir.mkdir()

    readme_file = docs_dir / "README.md"

    readme_file.write_text("Project_description")
    files = [readme_file]

    result = check_readme(files, tmp_path)

    assert result is False


def test_check_gitignore_ignores_nested_gitignore(tmp_path):
    docs_dir = tmp_path / "docs"
    docs_dir.mkdir()

    gitignore_file = docs_dir / ".gitignore"
    gitignore_file.write_text("this is gitignore")

    files = [gitignore_file]

    result = check_gitignore(files, tmp_path)

    assert result is False


def test_find_generated_folders_skips_git(tmp_path):
    git_folder = tmp_path / ".git"
    git_folder.mkdir()

    git_generated_folders = git_folder / "node_modules"
    git_generated_folders.mkdir()

    normal_generted_folder = tmp_path / "node_modules"
    normal_generted_folder.mkdir()

    results = find_generated_folders(tmp_path)

    assert normal_generted_folder in results
    assert git_generated_folders not in results
