# Calculate the Average of Tuple Elements 

numbers = (10, 20, 30, 40, 50) 
# numbers = (5, 10, 15, 20) 

sum = 0 
count = 0 

for i in numbers: 
    count += 1 
    sum += i 

average = sum / count 

print("Average =", average) 