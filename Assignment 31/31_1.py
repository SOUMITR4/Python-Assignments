import schedule
import time

def DisplayMessage(message):
    print(message)

def main():
    msg = input("Enter message: ")
    
    try:
        interval = int(input("Enter interval in seconds: "))
        if interval <= 0:
            print("Error: Interval must be greater than zero.")
            return
    except ValueError:
        print("Error: Please enter a valid number for seconds.")
        return

    schedule.every(interval).seconds.do(DisplayMessage, msg)
    print(f"\nScheduled! Displaying message every {interval} seconds...\n")

    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    main()