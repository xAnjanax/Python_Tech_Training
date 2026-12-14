# Count Even and Odd Numbers 

numbers = (10, 15, 20, 25, 30, 35) 
# numbers = (2, 4, 6, 8, 10) 
# numbers = (11, 22, 33, 44, 55, 66) 

even_count = 0 
odd_count = 0 

for i in range(len(numbers)): 
    if numbers[i]%2 == 0: 
        even_count += 1
    else: 
        odd_count += 1 

print("Even numbers:", even_count)
print("Odd numbers:", odd_count)
