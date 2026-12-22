file_content = open("students.txt", "w") 

inp1 = input("Name 1: ")
inp2 = input("Name 2: ")
inp3 = input("Name 3: ")

try:
    file_content.write(inp1 + "\n")
    file_content.write(inp2 + "\n")
    file_content.write(inp3 + "\n") 

    file_content.close()
except: 
    print("Error")

file_content = open("students.txt", "r")
lines = file_content.read()
print(lines, end="")