# Library fine band 

overdue_days = int(input("Enter the number of over due days: "))
charge = 0

if overdue_days == 0: 
    print("Charge:", charge)
elif overdue_days >= 1 and overdue_days <= 5: 
    charge = (2 * overdue_days) 
    print("Charge:", charge)
elif overdue_days >= 6: 
    charge = (5 * overdue_days) 
    print("Charge:", charge)

