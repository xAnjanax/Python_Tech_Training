# Separating Billing from Display 

def discount_bill(bill_value, disc_perc): 
    disc_value = bill_value - (bill_value*disc_perc/100) 
    return disc_value

def display_bill(discount_val, prepaid_amt):
    val = discount_val - prepaid_amt
    return val 

bill_val = int(input("Enter the bill amount: "))
discount_perc = int(input("Enter the discount percent: "))
prepaid = int(input("Enter the prepaid amount: "))

final_val = display_bill(bill_val, discount_perc) 
print("The final amount is: ", display_bill(final_val, prepaid))