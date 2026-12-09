# Room temperature status 

temperature = float(input("Enter the temperature: "))

if temperature < 20: 
    print("Cool")
elif temperature >= 20 and temperature <= 26: 
    print("Comfortable") 
else: 
    print("Warm")
