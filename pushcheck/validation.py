from pathlib import Path


# get the project path
def get_project_path():
    user_input = input("enter your project folder path: ").strip()

    if user_input == "":
        print("Error: No path provided")
        return None

    path_obj = Path(user_input)

    return path_obj


# result = get_project_path()
# print(type(result))
# print(result)


# validate that path exists in the directry
def validate_project_path(project_path):
    if not project_path.exists():
        print("error:path does not exists")

        return False

    if not project_path.is_dir():
        print("error:path is not in ths folder")

        return False

    print("project folder is validated succesfully")
    return True
