import os
import time


def read_file_contents(file_path):
    while True:
        print("\n" + "=" * 40)

        if not os.path.exists(file_path):
            print(f"Error: File '{file_path}' does not exist.")
        else:
            try:
                if os.path.getsize(file_path) == 0:
                    print(f"Notice: File '{file_path}' is empty.")
                else:
                    with open(file_path, "r", encoding="utf-8") as f:
                        print(f"Contents of '{file_path}':\n")
                        print(f.read())

            except PermissionError:
                print(f"Error: Permission denied to access '{file_path}'.")

            except Exception as e:
                print(f"Error: File cannot be opened. ({e})")

        print("=" * 40)

        time.sleep(60)


if __name__ == "__main__":
    target = "sample_to_read.txt"
    read_file_contents(target)