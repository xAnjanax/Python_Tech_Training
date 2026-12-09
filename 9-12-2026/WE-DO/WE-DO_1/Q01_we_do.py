# Packing Workshop Kits 

kit_count = int(input("Enter the kit count: "))
carton_capacity = int(input("Enter the carton capacity: "))

print("Number of unpacked kits:", carton_capacity % kit_count)
print("Number of full cartons:", int(kit_count/carton_capacity)) 