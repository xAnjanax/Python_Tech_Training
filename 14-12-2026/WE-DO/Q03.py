# Compare Lab Reservations 

morning_grp = {101, 102, 103, 106} 
afternoon_grp = {103, 104, 105, 106} 

union_calc = morning_grp | afternoon_grp
union_func = morning_grp.union(afternoon_grp) 

print("Union: ")
print("Calculation:", union_calc)
print("Function:", union_func)

intersection_calc = morning_grp & afternoon_grp 
intersection_func = morning_grp.intersection(afternoon_grp) 

print("Intersection: ")
print("Calculation:", intersection_calc)
print("Function:", intersection_func) 

morning_only_calc = morning_grp - afternoon_grp 
morning_only_func = morning_grp.difference(afternoon_grp) 

print("Morning Only Difference: ")
print("Calculation:", morning_only_calc)
print("Function:", morning_only_func) 

afternoon_only_calc = morning_grp - afternoon_grp 
afternoon_only_func = morning_grp.difference(afternoon_grp) 

print("Afternoon Only Difference: ")
print("Calculation:", afternoon_only_calc)
print("Function:", afternoon_only_func) 

sym_dif_calc = morning_only_calc ^ afternoon_only_calc 
sym_dif_func = morning_only_func.symmetric_difference(afternoon_only_func) 

print("Symmetric Difference: ")
print("Calculation:", sym_dif_calc)
print("Function:", sym_dif_func) 