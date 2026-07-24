import os
import shutil
import time
from datetime import datetime


def copy_txt_files(src_dir, dest_dir, log_file="copy_log.txt"):
    if not os.path.exists(src_dir):
        print(f"Error: Source directory '{src_dir}' does not exist.")
        return False
    if not os.path.exists(dest_dir):
        print(f"Error: Destination directory '{dest_dir}' does not exist.")
        return False

    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    for filename in os.listdir(src_dir):
        if filename.endswith(".txt"):
            src_path = os.path.join(src_dir, filename)
            dest_path = os.path.join(dest_dir, filename)

            try:
                shutil.copy2(src_path, dest_path)
                log_entry = (
                    f"[{now}] COPIED: '{src_path}' -> '{dest_path}'\n"
                )
                print(log_entry.strip())
            except Exception as e:
                log_entry = (
                    f"[{now}] FAILED: '{src_path}' | Error: {e}\n"
                )
                print(log_entry.strip())

            with open(log_file, "a") as f:
                f.write(log_entry)

    return True


def start_backup_service(src_dir, dest_dir):
    while True:
        print("Starting file copy scan...")
        copy_txt_files(src_dir, dest_dir)

        time.sleep(600)


if __name__ == "__main__":
    source = "./source_folder"
    destination = "./destination_folder"
    start_backup_service(source, destination)