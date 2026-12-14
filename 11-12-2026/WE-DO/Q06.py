# Tuple Slicing_1 

tuple1 = (10, 20, 30, 40, 50, 60, 70, 80)

print("Elements from index 2 to 6:", tuple1[2:6]) 

print("All elements:")
for i in range(len(tuple1)): 
    print(tuple1[i]) 

print("Elements from start to index 4:", tuple1[1:4]) 

print("Element from index 2 to end:", tuple1[2:])

print("Greater first index than the second:", tuple1[2:1]) 