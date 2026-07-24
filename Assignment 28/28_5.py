import os

def search_word_in_file(filename, word):
    if not os.path.exists(filename):
        print(f"Error: The file '{filename}' does not exist.")
        return

    with open(filename, 'r') as file:
        content = file.read()
        # Splitting into words ensures exact word match
        words = content.split()
        
        if word in words:
            print(f"The word '{word}' is found in {filename}.")
        else:
            print(f"The word '{word}' is NOT found in {filename}.")

def main():
    # Accepts space-separated filename and search word (e.g., Demo.txt Marvellous)
    user_input = input("Enter file name and search word (separated by space): ").strip().split()
    
    if len(user_input) != 2:
        print("Please provide both a file name and a target word.")
        return
        
    filename, search_term = user_input[0], user_input[1]
    search_word_in_file(filename, search_term)

if __name__ == "__main__":
    main()