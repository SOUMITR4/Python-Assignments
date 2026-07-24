import os

def display_line_by_line(filename):
    if not os.path.exists(filename):
        print(f"Error: The file '{filename}' does not exist.")
        return

    print(f"\n--- Contents of {filename} line by line ---")
    with open(filename, 'r') as file:
        for line in file:
            print(line, end='')  # strip trailing newline to avoid extra blank lines
    print()

def main():
    filename = input("Enter file name: ").strip()
    display_line_by_line(filename)

if __name__ == "__main__":
    main()