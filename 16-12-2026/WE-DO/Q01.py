# Day 11

list1 = [10, 20, 55, 60, 50, 40, 60] 

max_value = max(list1) 
# print(max_value) 

second_max_value = list1[0] 

for item in list1: 
    if item == max_value: 
        continue 
    else: 
        if second_max_value < item: 
            second_max_value = item 

print("The largest element: ", max_value)
print("The second largest element: ", second_max_value) 