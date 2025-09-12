# File Read & Write Challenge 🖋️
# Create a program that reads a file and writes a modified version to a new file.

try:
    # Error Handling Lab 🧪
    # Ask the user for a filename and handle errors if it doesn’t exist or can’t be read.
    filename = input("Enter the filename: ")

    with open(filename, "r") as file:
        content = file.read()

    # Modify the content (example: convert everything to uppercase)
    modified_content = content.upper()

    # Write modified version to a new file
    with open("new_file.txt", "w") as new_file:
        new_file.write(modified_content)

    print("Modified file created successfully as 'new_file.txt'.")

except FileNotFoundError:
    print("Error: The file does not exist.")
except IOError:
    print("Error: The file cannot be read.")
