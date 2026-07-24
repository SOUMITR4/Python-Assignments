import schedule
import time

def print_greeting():
    print("Namskar...")

schedule.every().day.at("09:00").do(print_greeting)

while True:
    schedule.run_pending()
    time.sleep(1)