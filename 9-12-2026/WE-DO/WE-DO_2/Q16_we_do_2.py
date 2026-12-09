# Safe Calculator 

operator = input("Enter your operator: ")

list_of_operators = {'+', '-', '*', '/', '%'}

if operator not in list_of_operators: 
    print("Invalid Operator")
else: 
    operand_1 = int(input("Enter your first operand: "))
    operand_2 = int(input("Enter your second operand: "))

    if (operator == '/' or operator == '%') and (operand_2 == 0): 
        print("Cannot divide by zero.") 
    else: 
        match(operator): 
            case '+': 
                print("Result:", operand_1 + operand_2) 
            case '-': 
                print("Result:", operand_1 - operand_2) 
            case '*':
                print("Result:", operand_1 * operand_2) 
            case '/': 
                print("Result:", operand_1 / operand_2)
            case '%': 
                print("Result:", operand_1 % operand_2) 
            # case _: 
            #     print("Invalid Operator.") 

        # print("Result:", operand_1, operator, operand_2) 