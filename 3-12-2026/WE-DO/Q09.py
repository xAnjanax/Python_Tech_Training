# Multiple Marks Display 

name1 = input()
mark1 = float(input()) 

name2 = input()
mark2 = float(input()) 

print(f"{"Name":<10}", f"{"Mark":>12}") 

print("------------------------") 

print(f"{name1:<12}" f"{mark1:>12.2f}")
print(f"{name2:<12}" f"{mark2:>12.2f}")
