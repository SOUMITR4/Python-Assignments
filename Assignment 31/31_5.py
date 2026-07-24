import os
import schedule
import time
from datetime import datetime

def log_file_count(dir_path):
    if not os.path.exists(dir_path):
        print(f"Error: Directory '{dir_path}' does not exist.")
        return

    file_count = 0
    for root, dirs, files in os.walk(dir_path):
        file_count += len(files)

    current_time = datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")
    
    log_entry = (
        f"Directory Path : {dir_path}\n"
        f"Number of Files: {file_count}\n"
        f"Date and Time  : {current_time}\n"
        f"----------------------------------------\n"
    )

    with open("DirectoryCountLog.txt", "a") as f:
        f.write(log_entry)

    print(f"Logged count for {dir_path} at {current_time}")

def main():
    dir_path = input("Enter directory path to monitor: ")
    
    log_file_count(dir_path) # First log run
    schedule.every(5).minutes.do(log_file_count, dir_path)

    print("Monitoring started (logging file count every 5 minutes)...")
    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    main()