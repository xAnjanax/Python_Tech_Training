# Courier counter 

weight = int(input("Enter the weight: "))

if weight > 20: 
    print("Rejected")
elif weight <= 20: 
    fragile_flag = int(input("Fragile or not: "))
    print("Accepted") 
    if fragile_flag == 1: 
        print("Padded Packaging")
    elif fragile_flag == 0: 
        print("Standard Packaging")
