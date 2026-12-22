message = "Hello World Number 3456!"

count_letters = 0 
count_digits = 0 
count_spaces = 0 

for char in message: 
    if char == " ": 
        count_spaces += 1
    # elif int(char) == True:
    elif char.isdigit():  
        count_digits += 1 
    elif type(char) == str: 
        count_letters += 1 

print("Number of spaces:", count_spaces)
print("Number of digits:", count_digits)
print("Number of letters:", count_letters)