import os

def count_lines(filename):
    if not os.path.exists(filename):
        print(f"Error: The file '{filename}' does not exist.")
        return

    with open(filename, 'r') as file:
        lines = file.readlines()
        print(f"Total number of lines in {filename}: {len(lines)}")

def main():
    filename = input("Enter file name: ").strip()
    count_lines(filename)

if __name__ == "__main__":
    main()