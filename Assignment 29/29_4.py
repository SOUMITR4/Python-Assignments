import os
import sys


def compare_files():
    if len(sys.argv) < 3:
        print(
            "Error: Please provide two file names as command line arguments."
        )
        print("Usage: python script_name.py <file1> <file2>")
        return

    file1 = sys.argv[1]
    file2 = sys.argv[2]

    if not os.path.exists(file1) or not os.path.exists(file2):
        print("Failure")
        return

    try:
        with open(file1, "r") as f1, open(file2, "r") as f2:
            if f1.read() == f2.read():
                print("Success")
            else:
                print("Failure")
    except Exception:
        print("Failure")


if __name__ == "__main__":
    compare_files()