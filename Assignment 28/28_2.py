import os

def count_words(filename):
    if not os.path.exists(filename):
        print(f"Error: The file '{filename}' does not exist.")
        return

    with open(filename, 'r') as file:
        content = file.read()
        words = content.split()
        print(f"Total number of words in {filename}: {len(words)}")

def main():
    filename = input("Enter file name: ").strip()
    count_words(filename)

if __name__ == "__main__":
    main()