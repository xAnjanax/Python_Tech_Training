file_content = open("students.txt", "r") 

try: 
    lines = file_content.readlines() 
    lines = list(lines)
    print(lines)
except: 
    print("Error Generating List.")