# PushCheck

PushCheck is a local Python CLI tool that helps developers inspect their projects before pushing changes to GitHub. It checks for potentially problematic files and folders, examines Git repository status, and displays findings in a terminal report.

PushCheck is read-only: it reports information and warnings without modifying project files or performing Git operations that change repository state

## Demo

The following two screenshots show the complete PushCheck terminal report

**Part 1**

![PushCheck Demo Part 1](docs/demo-1.png)

**Part 2**

![PushCheck Demo Part 2](docs/demo-2.png)

## Features

1. Project Inspection

- **Suspicious filenames:** Detects potentially sensitive filenames such as `.env`, `.env.*`, `credentials.json`, `secrets.json`, and `id_rsa`.
- **Generated folders:** Identifies generated directories `__pycache__`, `node_modules`, `.venv`, `dist`, and `build`.
- **Large files:** Flags files larger than 50 MB.
- **README check:** Checks whether a root-level `README.md` file exists.
- **Gitignore check:** Checks whether a root-level `.gitignore` file exists.
- **Directory scanning:** Recursively discovers project files while skipping `.git` and known generated directories.

2. Git Inspection

- **Repository detection**: Checks whether the selected project is a Git repository.
- **Repository Information**: Reports the repository root, current branch, and branch status, including detached HEAD status.
- **Working-tree Inspection**: Identifies unstaged, untracked, deleted, renamed and conflicted files.
- **Staged-file Inspection**: Lists files currently staged for commit.
- **Upstream detection**: Checks whether the current branch has an upstream branch configured.
- **Outgoing Commits**: Reports the number of commits ahead of the upstream branch and lists files changed in those commits.
- **Missing upstream warning**: Reports when an upstream branch is not configured.

3. Terminal Report

Displays project inspection results and Git information in a structured terminal report.

Warnings include suspicious filenames, generated folders, large files, missing README, .gitignore files, merge conflicts and missing upstream configuration.

## Requirements
- Python 3.10 or newer.
- Git for Git inspection features.

PushCheck uses Python's standard library for its main functionality and does not require additional runtime packages.

## Built With

- **Python**: Main programming language.
- **Python Standard Library**: Used for file
handling ,directry scanning, path validation and running Git commands.
- **Git**: Used to inspect repository information and file status.
- **pytest**: Used for automated testing.

## How to Use

1. Clone or download the repository.
2. Open a terminal in the Pushcheck directory
3. Run the program.

```bash
python pushcheck.py
```
4. Enter the path of the project you want to inspect.
5. Review the terminal report.

PushCheck can inspect projects that are not Git repositories. However,   Git-specific information will be unavailable for those projects.

## Run Tests

Install pytest if it is not already installed:

```bash
python -m pip install pytest
```
Run the test suite

```bash
python -m pytest
```

## Limitations

- Suspicious-file detection checks filenames, not file contents.
- Generated-folder detection uses a predefined list of directory names.
- Large-file detection uses a fixed threshold of 50 MB.
- Git inspection reports filenames and repository status, not file contents. Some Git information requires an upstream branch.
- PushCheck is read-only. It does not modify project files or perform Git operations such as staging, committing or pushing.

## Contributing

Contributions, bug reports and feature suggestions are welcome.
you can open an issue to report a poblem or suggest an improvement. You can also submit a pull request with changes.

## License
This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details

