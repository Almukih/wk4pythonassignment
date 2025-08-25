#A program that reads a file and writes a modified version to a new file.
#first create a file
file = open('input.txt', 'w')
file.write("Hello world!\nThis is a test file for file operations.")
file.close()

#read the content of the files
file = open('input.txt', 'r')
content=file.read()
print(content)
file.close()

#adding content to new file
file = open("input.txt", "a")
content=file.write("\nNew line added.")
print(content)
file.close()
file = open('input.txt', 'r')
content=file.read()
modified_content = content.upper()
file.close()

#write modified content to new file
new_file = open("output.txt", "w")
new_file.write(modified_content)
print(modified_content)
file.close()
new_file.close()



#Ask the user for a filename and handle errors if it doesn’t exist or can’t be read.
filename = input("Please enter a filename you'd love:")
try:
    file  = open (filename, 'r')
    content = file.read()
    print(content)
    file.close()
except FileNotFoundError:
    print("Error! The file does not exist.")
except IOError:
    print("error! The file cannot be read.") 
except Exception as e:
    print(f"An unexpected error occurred: {e}")

