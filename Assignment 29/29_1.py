import os


def check_file_exists():
    filename = input("Enter file name: ")

    if os.path.exists(filename):
        print(f"The file '{filename}' exists in the current directory.")
    else:
        print(f"The file '{filename}' does not exist in the current directory.")


if __name__ == "__main__":
    check_file_exists()