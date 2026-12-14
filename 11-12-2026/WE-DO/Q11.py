# Sum of Numbers in a Tuple 

numbers = (10, 20, 30, 40, 50, 60) 
sum = 0

print("Elements:")
for i in range(len(numbers)): 
    print(numbers[i])
    sum += numbers[i] 

print("Sum:", sum)