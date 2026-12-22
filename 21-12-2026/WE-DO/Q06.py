file_contents = open("students.txt", "a") 

try: 
    file_contents.write("\nSuresh")
    file_contents.close()
except: 
    print("Error") 

file_contents = open("students.txt", "r") 
lines = file_contents.readlines() 
print(lines) 