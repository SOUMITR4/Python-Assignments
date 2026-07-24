import os
import time
from datetime import datetime


def delete_empty_files(target_dir, log_file="deletion_log.txt"):
    if not os.path.exists(target_dir):
        print(f"Error: Directory '{target_dir}' does not exist.")
        return

    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    for root, _, files in os.walk(target_dir):
        for filename in files:
            file_path = os.path.join(root, filename)

            try:
                if os.path.getsize(file_path) == 0:
                    os.remove(file_path)
                    log_entry = f"[{now}] DELETED: {file_path}\n"
                    print(log_entry.strip())

                    with open(log_file, "a") as f:
                        f.write(log_entry)

            except PermissionError:
                err_msg = f"[{now}] PERMISSION DENIED: {file_path}\n"
                print(err_msg.strip())
                with open(log_file, "a") as f:
                    f.write(err_msg)
            except Exception as e:
                err_msg = f"[{now}] ERROR on {file_path}: {e}\n"
                print(err_msg.strip())


def start_cleanup_service(target_dir):
    while True:
        print("Scanning for empty files...")
        delete_empty_files(target_dir)

        time.sleep(3600)


if __name__ == "__main__":
    sample_directory = "./sample_test_dir"
    start_cleanup_service(sample_directory)