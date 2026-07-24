import os

def copy_file(source_file, dest_file):
    if not os.path.exists(source_file):
        print(f"Error: Source file '{source_file}' does not exist.")
        return

    with open(source_file, 'r') as src, open(dest_file, 'w') as dest:
        dest.write(src.read())
        print(f"Contents of {source_file} successfully copied into {dest_file}.")

def main():
    # Accepts space-separated file names (e.g., ABC.txt Demo.txt)
    user_input = input("Enter source and destination file names (separated by space): ").strip().split()
    
    if len(user_input) != 2:
        print("Please provide exactly two file names.")
        return
        
    source_file, dest_file = user_input[0], user_input[1]
    copy_file(source_file, dest_file)

if __name__ == "__main__":
    main()