# Check a workshop access code 

access_code = input("Enter your access code: ")

if "LAB" in access_code.strip().upper() and '-' not in access_code: 
    print("Accepted")
else: 
    print("Rejected") 