import os


def display_file_contents():
    filename = input("Enter file name: ")

    if os.path.exists(filename):
        try:
            with open(filename, "r") as file:
                print("\n--- File Contents ---")
                print(file.read())
        except Exception as e:
            print(f"An error occurred while reading the file: {e}")
    else:
        print(f"File '{filename}' not found.")


if __name__ == "__main__":
    display_file_contents()