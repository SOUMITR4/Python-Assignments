import os
import schedule
import time
from datetime import datetime

def scan_directory(dir_path):
    if not os.path.exists(dir_path):
        print(f"Directory not found: {dir_path}")
        return

    file_count = 0
    dir_count = 0

    # Walk through directory to count files and subdirectories
    for root, dirs, files in os.walk(dir_path):
        file_count += len(files)
        dir_count += len(dirs)

    current_time = datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")

    print("\n----------------------------------------")
    print(f"Directory Scanned: {dir_path}")
    print(f"Total Files: {file_count}")
    print(f"Total Subdirectories: {dir_count}")
    print(f"Scan Time: {current_time}")
    print("----------------------------------------\n")

def main():
    target_dir = input("Enter directory path to scan: ")
    
    scan_directory(target_dir)
    schedule.every(1).minutes.do(scan_directory, target_dir)

    print("Directory scanner started (running every minute)...")
    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    main()