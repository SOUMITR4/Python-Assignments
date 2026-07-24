import schedule
import time

def print_message():
    print("Coding Kar..!")

schedule.every(30).minutes.do(print_message)

while True:
    schedule.run_pending()
    time.sleep(1)