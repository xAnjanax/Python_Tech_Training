# Three digit number or not 

num = int(input()) 

if abs(num) >= 100 and abs(num) <= 999: 
    print("Yes, it is a three-digit number") 
else: 
    print("No, not a three digit number.")