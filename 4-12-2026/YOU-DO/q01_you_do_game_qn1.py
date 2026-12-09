'''

This is the solution for the GAME - You Do - 01 Problem 
Day 03 

This program resumes the main game, takes the input from the first player, 
then displays their move change and new position. 

''' 

game_title = "Snakes and Ladders"

print(game_title)
print("Two players race to square 100") 

first_player_name = input("Enter the First Player: ")
second_player_name = input("Enter the Second Player: ") 

print("First Player:", first_player_name)
print("Second Player:", second_player_name)

player_position = 0 

player_die_value = int(input("Enter player die [1-6]: "))
print("Player roll:", player_die_value) 

computer_die_value = int(input("Enter computer die [1-6]: "))
print("Computer roll:", computer_die_value) 

computer_position = 0 

print("\nSetup and rolls") 
print("First Player:", first_player_name)
print("Second Player:", second_player_name)
print("Player roll:", player_die_value)
print("Computer roll:", computer_die_value)

matchup_line = first_player_name + ' vs ' + second_player_name 

print("\nMatchup:", matchup_line) 

print("\nStarting positions") 

print(first_player_name + ":", player_position)
print(second_player_name + ":", computer_position) 

GOAL_SQUARE = 100 
print("Goal Square:", GOAL_SQUARE)

active_side = first_player_name 

print("Next turn:", first_player_name, f"(die {player_die_value})") 
print("Following turn:", second_player_name, f"(die {computer_die_value})") 

player_roll = int(input("Enter " + first_player_name + "'s die [1-6]: ")) 
if player_roll == 1: 
    print(first_player_name, "enters: ", player_position, " -> ", player_position + player_roll) 
    player_position += player_roll
print("Positions:", first_player_name, player_position, ",", second_player_name, computer_position)

computer_roll = int(input("Enter " + second_player_name + " die [1-6]: ")) 
if computer_roll == 1: 
    print(second_player_name, "enters: ", computer_position, " -> ", computer_position + computer_roll)
    computer_position += computer_roll 
print("Positions:", first_player_name, player_position, ",", second_player_name, computer_position)

player_roll = int(input("Enter " + first_player_name + "'s die [1-6]: ")) 
print(first_player_name, "enters: ", player_position, " -> ", player_position + player_roll) 
player_position += player_roll
print("Positions:", first_player_name, player_position, ",", second_player_name, computer_position)

computer_roll = int(input("Enter " + second_player_name + " die [1-6]: ")) 
print(second_player_name, "enters: ", computer_position, " -> ", computer_position + computer_roll)
computer_position += computer_roll 
print("Positions:", first_player_name, player_position, ",", second_player_name, computer_position)

# ... 

print("\nFinish rule check") 
candidate_position, temp_comp_pos = 97, 92 
player_roll = int(input("Enter " + first_player_name + "'s die [1-6]: ")) 
if (player_roll + candidate_position) > GOAL_SQUARE: 
    print(first_player_name, "at", candidate_position, ": overshoot")
elif (player_roll + candidate_position) < GOAL_SQUARE: 
    print(first_player_name, "enters: ", player_position, " -> ", player_position + player_roll) 
    # player_position += player_roll
    # player_position = player_roll + candidate_position 
    print("Positions:", first_player_name, candidate_position, ",", second_player_name, temp_comp_pos)
elif (player_roll + candidate_position == GOAL_SQUARE): 
    print(first_player_name, "at", candidate_position, ": wins at", GOAL_SQUARE)
    print("Positions:", first_player_name, player_position, ",", second_player_name, temp_comp_pos)

# ... 

print("\nMain game resumes")
player_roll = int(input("Enter " + first_player_name + "'s die [1-6]: ")) 
print(first_player_name, "enters: ", player_position, " -> ", player_position + player_roll) 
print("Positions:", first_player_name, player_position, ",", second_player_name, computer_position)

