import os
import time
from datetime import datetime


def create_file_every_minute():
    while True:
        now = datetime.now()

        filename = now.strftime("File_%d_%m_%Y_%H_%M_%S.txt")
        creation_date = now.strftime("%Y-%m-%d")
        creation_time = now.strftime("%H:%M:%S")

        content = (
            f"Filename: {filename}\n"
            f"Creation Date: {creation_date}\n"
            f"Creation Time: {creation_time}\n"
        )

        with open(filename, "w") as f:
            f.write(content)

        print(f"[{creation_time}] Created file: {filename}")

        time.sleep(60)


if __name__ == "__main__":
    create_file_every_minute()