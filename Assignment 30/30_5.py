import schedule
import time
from datetime import datetime

def log_datetime():
    current_time = datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")
    log_entry = f"Task executed at: {current_time}\n"
    
    with open("Marvellous.txt", "a") as file:
        file.write(log_entry)

schedule.every(5).minutes.do(log_datetime)

while True:
    schedule.run_pending()
    time.sleep(1)