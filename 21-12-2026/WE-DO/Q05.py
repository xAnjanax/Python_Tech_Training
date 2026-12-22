# Read will read the file in binary format 
# Readlines will read and interpret the file as a text file 

list1 = [] 

n = 3 
file_contents = open("students.txt", "w") 

for i in range(3): 
    try: 
        name1 = input()
        list1.append(name1 + "\n") 
    except: 
        print("Error reading names") 

try: 
    file_contents.writelines(list1) 
except: 
    print("Error writing names to file")
file_contents = open("students.txt", 'r')
lines = file_contents.read() 

print(lines)