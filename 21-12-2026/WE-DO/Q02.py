file_contents = open("students.txt", "r") 

iter = 2

try: 
    while(iter > 0): 
        lines = file_contents.readline() 
        print(lines, end = "") 
        iter -= 1 
except: 
    print("Error reading file.")