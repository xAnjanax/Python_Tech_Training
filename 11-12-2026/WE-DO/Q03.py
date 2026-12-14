# Traversing a Tuple and Finding Its Length 

tuple1 = (2, 4, 6, 8, 10, 12) 
# tuple2 = (5, 10, 15, 20) 

count = 0 

for i in tuple1:
    count = count + 1

print("Length of Tuple:", count)
print("Tuple elements: ")

for i in tuple1: 
    print(i) 