# Maintain a Course Fee Register 

fees = {"Python": 2500, "C++":2000, "SQL": 1800} 

# for course, fee in fees.items(): 
#     print("Course Name:", course.keys())
#     print("Fees:", i.values())
#     print() 

# print("Courses:", list(fees.keys()))
for course in fees.keys(): 
    print(course)

print("\nFees") 
for fee in fees.values(): 
    print(fee) 

print(fees.get("Java")) 

fees.update({"Python": 2700}) 
fees.update({"Git": 1200}) 

fees.pop("C++") 

print(fees.items()) 