

list_1 = [10, 15, 20, 25, 30, 35, 40, 45, 50] 

even_nums_list = []
odd_nums_list = []

for item in list_1: 
    if item % 2 == 0: 
        even_nums_list.append(item)
    else: 
        odd_nums_list.append(item) 

print(even_nums_list)
print(odd_nums_list) 