import schedule
import time
from datetime import datetime

def display_datetime():
    current_time = datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")
    print(f"Current Date and Time: {current_time}")

schedule.every(1).minutes.do(display_datetime)

while True:
    schedule.run_pending()
    time.sleep(1)