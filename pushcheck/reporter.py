def print_report(results):
    print("----------  Pushcheck report -----------")

    suspicious_files = results["suspicious"]
    print("Suspicious files found:", len(suspicious_files))

    for file in suspicious_files:
        print("warning:", file)

    generated_folders = results["generated"]
    count = len(generated_folders)
    print("generated folders found:", count)
    for folder in generated_folders:
        print("warning:", folder)

    large_files = results["large"]
    count = len(large_files)
    print("large files found:", count)
    for item in large_files:
        file, file_size = item
        file_size_mb = file_size / (1024 * 1024)
        print(f"warning: {file} — {file_size_mb:.2f} MB")

    readme_exists = results["readme"]
    if readme_exists:
        print("README.md found")
    else:
        print("WARNING: readme.md is missing")

    gitignore_exists = results["gitignore"]

    if gitignore_exists:
        print(".gitignore found")
    else:
        print("WARNING: .gitignore is missing")

    staged_files = results["staged"]
    print("staged files found", len(staged_files))
    for file in staged_files:
        print("staged:", file)

    suspicious_count = len(suspicious_files)
    generated_count = len(generated_folders)
    large_count = len(large_files)

    readme_warning = 0
    if not readme_exists:
        readme_warning = 1

    gitignore_warning = 0
    if not gitignore_exists:
        gitignore_warning = 1

    total_warnings = (
        suspicious_count
        + generated_count
        + large_count
        + readme_warning
        + gitignore_warning
    )

    print("Total warnings:", total_warnings)
