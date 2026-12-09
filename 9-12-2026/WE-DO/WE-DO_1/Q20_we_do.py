# Exact-finish game turns 

starting_pos1 = int(input("Enter position 1: "))

while(starting_pos1 < 0 or starting_pos1 > 19): 
    print("Please enter a position between 1-19.")
    starting_pos1 = int(input("Enter position 1: "))

starting_pos2 = int(input("Enter position 2: ")) 

while(starting_pos2 < 0 or starting_pos2 > 19): 
    print("Please enter a position between 1-19.")
    starting_pos2 = int(input("Enter position 2: "))

pos1 = starting_pos1 
pos2 = starting_pos2 

turnValue = 0 

while(pos1 != 20 and pos2 != 20): 
        if turnValue % 2 == 0: 
            print("Player 1's turn") 
            turnValue += 1 
            dieValue = int(input("Enter the die value: "))

            while(dieValue < 0 or dieValue > 6): 
                print("Please enter a value between 1-6.")
                dieValue = int(input("Enter the die value: "))

            if pos1 == 0 and dieValue == 1: 
                pos1 += dieValue 
                print("Pos1:", pos1)
            elif pos1 + dieValue > 0 and pos1 + dieValue <= 19: 
                pos1 += dieValue 
                print("Pos1:", pos1) 
            elif pos1 + dieValue == 20: 
                print("Player 1 wins.")
                pos1 += dieValue
                # break
            elif pos1 + dieValue > 20: 
                print("Crossed 20. Invalid")

        else: 
            print("Player 2's turn")
            turnValue += 1 
            dieValue = int(input("Enter the die value: "))

            while(dieValue < 0 or dieValue > 6): 
                print("Please enter a value between 1-6.")
                dieValue = int(input("Enter the die value: "))

            if pos2 == 0 and dieValue == 1: 
                pos2 += dieValue 
                print("Pos2:", pos2)
            elif pos2 + dieValue > 0 and pos2 + dieValue <= 19: 
                pos2 += dieValue 
                print("Pos2:", pos2) 
            elif pos2 + dieValue == 20: 
                print("Player 2 wins.")
                pos2 += dieValue
                # break
            elif pos2 + dieValue > 20: 
                print("Crossed 20. Invalid")
