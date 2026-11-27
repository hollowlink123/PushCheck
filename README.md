# PushCheck

PushCheck is a local Python CLI tool that checks your project for common issues before you push it to GitHub. It helps you identify potentially problematic files and folders before publishing your project.

## Features

- **Suspicious filenames:** Detects potentially sensitive filenames such as `.env`, `credentials.json`, `secrets.json`, and `id_rsa`.
- **Generated folders:** Detects folders such as `__pycache__`, `node_modules`, `.venv`, `dist`, and `build`.
- **Large files:** Flags files larger than 50 MB.
- **README check:** Checks whether the project contains a `README.md` file.
- **Gitignore check:** Checks whether the project contains a `.gitignore` file.
- **Git staged files:** Lists files currently staged for commit in a Git repository.

## How to Use

1. Download or clone this repository.
2. Make sure Python 3.10 or newer is installed.
3. Open a terminal in the PushCheck folder.
4. Run:

```bash
python pushcheck.py
```

5. Enter the path of the project you want to inspect.
6. Review the warnings and staged-file information in the report.

## Run Tests

Install pytest if it is not already installed:

```bash
python -m pip install pytest
```

Run the tests:

```bash
python -m pytest
```

## Limitations

- Suspicious-file detection checks filenames only, not file contents.
- A suspicious filename does not necessarily mean the file contains sensitive information.
- Git staged-file detection lists staged filenames; it does not inspect their contents.
- PushCheck does not modify or delete scanned project files.
- PushCheck does not block Git commits or pushes.
- A clean report does not guarantee that a project is safe to publish.

## License

MIT