# PushCheck

A local Python CLI tool that checks your project for common issues before pushing it to GitHub.

## Features

- **Suspicious filenames:** Detects filenames such as `.env`, `credentials.json`, `secrets.json`, and `id_rsa`.
- **Generated folders:** Detects folders such as `__pycache__`, `node_modules`, `.venv`, `dist`, and `build`.
- **Large files:** Flags files larger than 50 MB.
- **README check:** Checks whether a project contains `README.md`.
- **Gitignore check:** Checks whether a project contains `.gitignore`.

## How to use

1. Download or clone this repository.
2. Make sure Python 3.10 or newer is installed.
3. Open a terminal in the PushCheck folder.
4. Run:

```bash
python pushcheck.py
```

5. Enter the path of the project you want to inspect.
6. Review the warnings in the generated report.

## Run tests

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
- A warning does not necessarily mean a file contains sensitive information.
- PushCheck does not modify or delete scanned project files.
- A clean report does not guarantee that a project is safe to publish.

## License

MIT
