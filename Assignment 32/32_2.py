import os
import time
from datetime import datetime


def monitor_file_size(target_file_path):
    log_file = "FileSizeLog.txt"

    while True:
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        if os.path.exists(target_file_path):
            file_size = os.path.getsize(target_file_path)
            log_entry = f"[{now}] File Path: {target_file_path} | Size: {file_size} bytes\n"
        else:
            log_entry = (
                f"[{now}] File Path: {target_file_path} | Error: File does not exist\n"
            )

        with open(log_file, "a") as f:
            f.write(log_entry)

        print(f"Logged: {log_entry.strip()}")

        time.sleep(30)


if __name__ == "__main__":
    target = "example.txt"
    monitor_file_size(target)