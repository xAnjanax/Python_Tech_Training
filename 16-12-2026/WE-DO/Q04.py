

list_of_values = [70, -1, 90, 70, 90, 101, 85] 

# Assuming that valid values fall within the range of (0 to 100) 

valid_values = []

for item in list_of_values: 
    if item >= 0 and item <= 100: 
        valid_values.append(item) 

max_value = max(valid_values) 
second_max_value = valid_values[0]

for item in valid_values:     
    if item == max_value: 
        continue 
    elif item > second_max_value: 
        second_max_value = item 

print(valid_values) 
print("Largest:", max_value)
print("Runner-up:", second_max_value) 