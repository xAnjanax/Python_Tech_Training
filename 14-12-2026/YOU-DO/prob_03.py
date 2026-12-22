# Plan Two Workshop Sessions 

equipment_codes = {"K1", "K2", "K3", "K4", "K5"} 
electronics_codes = {"K2", "K4", "K5", "K6"} 

print("Union:", equipment_codes.union(electronics_codes)) 

print("Intersection:", equipment_codes.intersection(electronics_codes)) 

print("Difference for equipment_codes:", equipment_codes.difference(electronics_codes)) 
print("Difference for electronics_codes:", electronics_codes.difference(equipment_codes)) 

print("Symmetric Difference:", equipment_codes.symmetric_difference(electronics_codes))

if equipment_codes.union(electronics_codes) == equipment_codes.symmetric_difference(electronics_codes): 
    print("Match")
else: 
    print("Do not Match")