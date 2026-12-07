from pathlib import Path

from pushcheck.scanner import scan_project
from pushcheck.checks import run_all_checks
from pushcheck.reporter import print_report
from pushcheck.validation import get_project_path, validate_project_path


def main():

    project_path = get_project_path()

    if project_path is None:
        return

    validate_result = validate_project_path(project_path)

    if validate_result is False:
        return

    print("\nProject validated successfully.")
    print("Starting project scan...\n")

    files = scan_project(project_path)

    print(f"Files discovered: {len(files)}")

    result = run_all_checks(files, project_path)
    print_report(result)


if __name__ == "__main__":
    main()
