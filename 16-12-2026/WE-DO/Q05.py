
at_list_1 = ["Asha", "Bala", "Asha"] 
at_list_2 = ["Bala", "Chitra"] 

at_1_only = []
at_2_only = []

print("List 1:", at_list_1)
print("List 2:", at_list_2)

for item in at_list_1: 
    if item in at_list_2 or item in at_1_only: 
        # print(item)
        continue 
    else: 
        at_1_only.append(item) 

for item in at_list_2: 
    if item in at_list_1 or item in at_2_only: 
        # print(item)
        continue 
    else: 
        at_2_only.append(item) 

print("First-Round only names:", at_1_only)
print("Second-Round only names:", at_2_only) 