# Skip Diagonal in Grid 

num = int(input("Enter your number: "))

# for i in range(1, num+1): 
#     for j in range(1, num+1): 
#         if (i == j): 
#             continue 
#         else: 
#             print(i, j)

for i in range(1, num+1): 
    for j in range(1, num+1): 
        if (i == j): 
            print(" X ", end = " ") 
        else: 
            print(" O ", end = " ")
    print()