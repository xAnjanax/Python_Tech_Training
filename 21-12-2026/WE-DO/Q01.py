# Read the entire file 

file_contents = open("WE-DO/students.txt", "r") 

try: 
    lines = file_contents.read()
    print(lines)
except: 
    print("Error reading file")