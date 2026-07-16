#Task 5: File Organizer
#Objective:Automatically organize files into folders.

import os
import shutil

# Dictionary mapping folder names to their corresponding file extensions
FILE_CATEGORIES = {
    "Images": ['.jpg', '.jpeg', '.png', '.gif', '.svg'],
    "Docs": ['.pdf', '.docx', '.doc', '.txt', '.xlsx', '.pptx', '.csv'],
    "Videos": ['.mp4', '.mkv', '.avi', '.mov'],
    "Audio": ['.mp3', '.wav', '.flac'],
    "Archives": ['.zip', '.tar', '.gz', '.rar']
}

def organize_files(directory):
    # Verify the directory exists 
    if not os.path.exists(directory):
        print(f" Error: The directory '{directory}' does not exist.")
        return

    print(f"\nScanning directory: {directory}...\n")
    moved_count = 0

    # Iterate through all items in the specified directory
    for filename in os.listdir(directory):
        file_path = os.path.join(directory, filename)

        # We only want to move files, skip existing directories
        if os.path.isdir(file_path):
            continue

        # Extract the file extension (and convert to lowercase for accurate matching)
        _, ext = os.path.splitext(filename)
        ext = ext.lower()

        # Determine which folder the file belongs in
        target_folder_name = "Others" # Fallback for unknown file types
        for category, extensions in FILE_CATEGORIES.items():
            if ext in extensions:
                target_folder_name = category
                break

        # Create the full path for the target folder
        target_folder_path = os.path.join(directory, target_folder_name)

        # Automatically create the folder if it doesn't already exist
        if not os.path.exists(target_folder_path):
            os.makedirs(target_folder_path)

        # Define the final destination path for the file
        destination = os.path.join(target_folder_path, filename)

        # Move the file
        try:
            shutil.move(file_path, destination)
            print(f"✅ Moved: {filename} -> {target_folder_name}/")
            moved_count += 1
        except Exception as e:
            print(f" Error moving {filename}: {e}")

    print(f"\n--- Organization Complete! ---")
    print(f"Successfully moved {moved_count} files into their respective folders.")

def main():
    print("--- Automated File Organizer ---")
    print("This script will sort files into Images, Docs, Videos, etc.")
    
    # Prompt the user for the target directory
    target_path = input("\nEnter the absolute path of the folder to organize \n(Or just press Enter to organize the current directory): ").strip()
    
    # Default to the current working directory if no input is provided
    if not target_path:
        target_path = os.getcwd()
        
    organize_files(target_path)

if __name__ == "__main__":
    main()
