# Count accepted readings 

upper_limit_value = 0 
accepted = 0 
total = 0
# arr = []

arr = [int(input()) for _ in range(5)] 
# arr = int(input())

# for i in range(0, 5): 
#     print(arr[i])

for i in range(5): 
    if arr[i] == 0: 
        break 
    if arr[i] < 0: 
        continue
    else: 
        accepted += 1 
        total += arr[i] 

print("Accepted:", accepted)
print("Total:", total)