# Count Occurrences of an Element 

tuple1 = (10, 20, 10, 30, 10, 40) 
target_element = 10 
count = 0 

for i in range(len(tuple1)): 
    if tuple1[i] == target_element: 
        count += 1 

print(target_element, "occurs", count, "times")