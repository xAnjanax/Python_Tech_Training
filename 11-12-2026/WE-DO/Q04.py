# Mutability of Tuples: Modifying a List Inside a Tuple 

tuple2 = (1, 2, 3, [8, 9])

tuple2[3][1] = 10 

print("Modified Tuple:", tuple2)