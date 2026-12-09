# Lab access 

age = int(input("Enter the age flag status: "))
badge = int(input("Enter the badge flag status: "))

if badge == 0: 
    print("Badge Required.") 
elif badge == 1: 
    if age == 1: 
        print("Access Granted.") 
    elif age == 0: 
        print("Age requirement not met.")