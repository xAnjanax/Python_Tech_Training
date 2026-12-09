# Find primes in a range 
# re check this 

sum = 0 
start = int(input("Enter start: "))
end = int(input("Enter end: "))

temp = 2

# for i in range(start, end): 
#     for j in range(2, i): 
#         if i % j == 0: 
#             break 
#     else: 
#         print(i, end = " ")
#         sum += 1 

for i in range(start, end): 
    if i % temp == 0: 
        continue 
    else: 
        print(i, end = " ")
        sum += 1 
    temp += 1 

print("Sum:", sum)