import os
import sys


def copy_file_contents():
    # Ensure command line argument is provided
    if len(sys.argv) < 2:
        print("Error: Please provide the source file name as an argument.")
        print("Usage: python script_name.py <source_file>")
        return

    source_file = sys.argv[1]
    destination_file = "Demo.txt"

    if os.path.exists(source_file):
        try:
            with open(source_file, "r") as src, open(
                destination_file, "w"
            ) as dest:
                dest.write(src.read())
            print(
                f"Successfully copied contents from '{source_file}' to '{destination_file}'."
            )
        except Exception as e:
            print(f"An error occurred: {e}")
    else:
        print(f"Source file '{source_file}' does not exist.")


if __name__ == "__main__":
    copy_file_contents()