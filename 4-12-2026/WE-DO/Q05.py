# Valid Triangle Check 

side_1 = int(input("Side 1: "))
side_2 = int(input("Side 2: "))
side_3 = int(input("Side 3: ")) 

if side_1 == 0 or side_2 == 0 or side_3 == 0: 
    print("Invalid input. Sides must be positive integers.")
elif (side_1 + side_2 > side_3) and (side_1 + side_3 > side_2) and (side_2 + side_3 > side_1) and not(side_1 == 0 or side_2 == 0 or side_3 == 0): 
    print("Valid Triangle") 
else: 
    print("Not a valid triangle") 

