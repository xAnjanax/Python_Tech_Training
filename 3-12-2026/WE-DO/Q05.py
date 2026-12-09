# Print roll number with leading zeros 

roll_no = input("Number: ") 

while len(roll_no) < 5: 
    roll_no = '0' + roll_no 

print("Roll Number:", roll_no) 