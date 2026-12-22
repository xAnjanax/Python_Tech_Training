# Compare Pahse Tokens 

str1 = "  Game LAB " 
str2 = "game lab" 

temp1 = str1.lower() 
temp2 = str2.lower() 

count_1 = 0 
count_2 = 0 
max = 0 

if len(temp1) < len(temp2): 
    min = len(temp1) 
    print(min, "1")
else: 
    min = len(temp2) 
    print(min, "2")

for i in range(min): 
    if temp1[i] in temp2: 
        count_1 += 1 

# for i in range(max): 
#     if temp2[i] == temp1[i]: 
#         count_2 += 1

print("Count of 1:", count_1)
print("Count of 2:", count_2)