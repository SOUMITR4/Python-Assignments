import os


def count_string_frequency():
    user_input = input("Enter file name and search string (space-separated): ")
    parts = user_input.split(maxsplit=1)

    if len(parts) < 2:
        print("Error: Please enter both a file name and a search string.")
        return

    filename, search_string = parts[0], parts[1]

    if not os.path.exists(filename):
        print(f"File '{filename}' does not exist.")
        return

    try:
        with open(filename, "r") as file:
            content = file.read()
            count = content.count(search_string)
            print(
                f'The string "{search_string}" appears {count} times in {filename}.'
            )
    except Exception as e:
        print(f"An error occurred: {e}")


if __name__ == "__main__":
    count_string_frequency()