file_contents = open("students.txt", "w") 

list1 = []

for i in range(3): 
    try: 
        name1 = input()
        list1.append(name1 + "\n") 
    except: 
        print("Error reading names") 

file_contents.writelines(list1)

file_contents.close() 

file_contents = open("students.txt", "r") 
lines = file_contents.read() 

print(lines)