# Ticket Desk Menu 

print("1. New Ticket")
print("2. Cancel Ticket")
print("3. View Ticket") 

choice = int(input("Enter your choice: "))

match choice:
    case 1:
        print("New Ticket booking page opening...")
    case 2: 
        print("Cencelling ticket...")
    case 3: 
        print("Ticket page opening...")
    case _: 
        print("Invalid Choice.")
