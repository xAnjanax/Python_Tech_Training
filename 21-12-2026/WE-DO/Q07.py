# file_contents = open("students.txt", "r") 

with open("students.txt", "r") as file: 
    lines = file.read() 

print(lines)