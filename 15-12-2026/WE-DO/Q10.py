# Format an event receipt 

attendee_name = input("Enter the attendee name: ") 
ticket_qty = int(input("Enter the ticket quantity: "))
price_per_ticket = float(input("Enter the price per ticket: ")) 

print("Attendee Name:", attendee_name) 
print("Ticket Quantity:", ticket_qty) 
print(f"Total Price: {ticket_qty * price_per_ticket:.2f}") 

