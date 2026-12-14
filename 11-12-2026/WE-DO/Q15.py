# Extended Tuple Unpacking 

tuple1 = (10, 20, 30, 40, 50) 

first, *remaining, last = tuple1

print("First:", first)
print("Remaining:", remaining)
print("Last:", last)