# Draw a diagonal cross 

num = int(input("Side Length: "))

temp = num

for i in range(1, num+1): 
    for j in range(1, num+1): 
        if (i == j) or (j == temp): 
            print(" * ", end = " ")
            if (j == temp): 
                temp -= 1 
        else: 
            print(" . ", end = " ")
    print()

