import schedule
import time
from datetime import datetime

def create_log_file():
    now = datetime.now()
    
    # Filename format: MarvellousLog_DD_MM_YYYY_HH_MM_SS.txt
    filename = f"MarvellousLog_{now.strftime('%d_%m_%Y_%H_%M_%S')}.txt"
    formatted_time = now.strftime("%d-%m-%Y %I:%M:%S %p")
    
    content = f"Log file created successfully.\nCreation Time: {formatted_time}\n"
    
    with open(filename, "w") as f:
        f.write(content)
        
    print(f"Created log file: {filename}")

def main():
    create_log_file()
    schedule.every(10).minutes.do(create_log_file)

    print("Log generator running (creates a new file every 10 minutes)...")
    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    main()