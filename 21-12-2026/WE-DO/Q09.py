
try: 
    file_contents = open("students.txt", "r") 
    lines = file_contents.read()
    print(lines)
except FileNotFoundError: 
    print("File not found!") 
