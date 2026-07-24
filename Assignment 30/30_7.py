import os
import shutil
import schedule
import time
from datetime import datetime

def perform_backup(src_file, dest_dir):
    try:
        # Get base name and extension from source file
        base_name, extension = os.path.splitext(os.path.basename(src_file))
        
        # Timestamp formatting for filename and log
        timestamp_filename = datetime.now().strftime("%d_%m_%Y_%H_%M_%S")
        timestamp_log = datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")
        
        # Generate new backup file name
        new_filename = f"{base_name}_{timestamp_filename}{extension}"
        dest_file_path = os.path.join(dest_dir, new_filename)
        
        # Copy file
        shutil.copy(src_file, dest_file_path)
        
        # Log successful backup
        log_message = f"Backup completed successfully at {timestamp_log}\n"
        with open("backup_log.txt", "a") as log_file:
            log_file.write(log_message)
            
        print(f"Backup created: {dest_file_path}")

    except Exception as e:
        print(f"Backup failed: {e}")

def main():
    source_file = input("Enter the source file path: ")
    destination_directory = input("Enter the destination directory path: ")

    schedule.every(1).hours.do(perform_backup, source_file, destination_directory)
    
    perform_backup(source_file, destination_directory)

    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    main()