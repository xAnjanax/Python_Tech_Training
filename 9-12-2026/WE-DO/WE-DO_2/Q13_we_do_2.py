# Instructed to skip 12 

# Two alerts at the help desk 

waiting_visitors = int(input("Enter the number of waiting visitors: "))
open_counters = int(input("Enter the number of open counters: "))

if waiting_visitors > 10: 
    print("Open another counter")

elif open_counters == 0: 
    print("Call a supervisor")

else: 
    print("No action needed")
