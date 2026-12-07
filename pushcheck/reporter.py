def print_report(results):
    print("===========================================")
    print("             PUSHCHECK REPORT")
    print("===========================================")

    print("\n1. PROJECT INFORMATION")
    print("-" * 40)

    repository_info = results["repository_info"]
    if repository_info is None:
        print("NOT a Git repository")
    else:
        repository_root = repository_info["repository_root"]
        current_branch = repository_info["current_branch"]
        branch_status = repository_info["branch_status"]

        print("Repository root", repository_root)
        print("Current branch", current_branch)
        print("Branch status", branch_status)

    print("\n2. GIT STATUS")
    print("-" * 40)

    outgoing_info = results["outgoing_info"]

    no_upstream_warning = 0

    if outgoing_info is None:
        print("Outgoing commit information unavailable")

    elif outgoing_info.get("status") == "no_upstream":
        no_upstream_warning = 1
        print("Warning: No upstream branch configured")

    else:
        upstream_branch = outgoing_info["upstream_branch"]
        outgoing_commit_count = outgoing_info["outgoing_commit_count"]
        outgoing_changed_files = outgoing_info["outgoing_changed_files"]

        print("Upstream_branch", upstream_branch)
        print("Outgoing_commit_count", outgoing_commit_count)
        print("Outgoing_changed_files", outgoing_changed_files)

        if outgoing_changed_files == []:
            print("No changed files in outgoing commit")
        else:
            print("Outgoing changed files:")
            for file in outgoing_changed_files:
                print(file)

    working_tree = results["working_tree"]
    conflicted_files = None

    if working_tree is None:
        print("Working-tree information is unavailable")
    else:
        unstaged_files = working_tree["unstaged_files"]
        print("Number of unstaged files:", len(unstaged_files))
        print("  Files:")
        for file in unstaged_files:
            print("   ", file)

        print()

        untracked_files = working_tree["untracked_files"]
        print("Number of untracked files:", len(untracked_files))
        for file in untracked_files:
            print(file)

        deleted_files = working_tree["deleted_files"]
        print("Number of deleted files:", len(deleted_files))
        for file in deleted_files:
            print(file)

        renamed_files = working_tree["renamed_files"]
        print("Number of renamed files:", len(renamed_files))
        for file in renamed_files:
            print(file)

        conflicted_files = working_tree["conflicted_files"]
        print("Number of conflicted files:", len(conflicted_files))
        for file in conflicted_files:
            print(file)

    print()

    staged_files = results["staged"]
    if staged_files is None:
        print("Staged-file information is unavailable")
    else:
        print("Staged files found:", len(staged_files))
        for file in staged_files:
            print("staged:", file)

    print("\n3. PROJECT CHECKS")
    print("-" * 40)

    suspicious_files = results["suspicious"]
    print("Suspicious files found:", len(suspicious_files))

    generated_folders = results["generated"]
    count = len(generated_folders)
    print("generated folders found:", count)

    large_files = results["large"]
    count = len(large_files)
    print("large files found:", count)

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

    print("\n4. WARNINGS")
    print("-" * 40)

    for file in suspicious_files:
        print("warning:", file)

    for folder in generated_folders:
        print("warning:", folder)

    for item in large_files:
        file, file_size = item
        file_size_mb = file_size / (1024 * 1024)
        print(f"warning: {file} — {file_size_mb:.2f} MB")

    suspicious_count = len(suspicious_files)
    generated_count = len(generated_folders)
    large_count = len(large_files)
    conflicted_count = len(conflicted_files) if conflicted_files is not None else 0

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
        + conflicted_count
        + no_upstream_warning
    )

    print("Total warnings:", total_warnings)
