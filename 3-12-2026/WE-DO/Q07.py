# Simple Interest 

principle = int(input("P = "))
rate = int(input("R = "))
time = int(input("T = "))

simple_interest = (principle * rate * time) / 100 

print("Simple Interest = Rs", f"{simple_interest:^6.2f}") 