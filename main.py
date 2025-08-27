# File Read & Write Challenge
# Create a program that reads a file and writes a modified version to a new file
file = open('newFile.txt', 'r')
content = file.read()
file.close()
    
# Create modified version (adding "MODIFIED: " to each line)
modified_content = "MODIFIED: " + content
    
# Write modified version to new file
new_file = open('modified_newFile.txt', 'w')
new_file.write(modified_content)
new_file.close()
print("Modified file created successfully!")

# Error Handling Lab 
# Ask the user for a filename and handle errors if it doesn't exist or can't be read
filename = input("Enter a filename to read: ")

try:
    file = open(filename, 'r')
    content = file.read()
    print(content)
    file.close()
except FileNotFoundError:
    print("The file does not exist.")
finally:
    print("File operation completed.")