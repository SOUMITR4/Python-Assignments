import schedule
import time

def print_message(msg):
    print(f"\n[Scheduled Task]: {msg}\n")

def main():
    schedule.every().monday.at("09:00").do(print_message, "Start your weekly goals")
    schedule.every().wednesday.at("17:00").do(print_message, "Review your weekly progress")
    schedule.every().friday.at("18:00").do(print_message, "Weekly work completed")

    print("Weekly schedule started. Waiting for jobs...")
    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    main()