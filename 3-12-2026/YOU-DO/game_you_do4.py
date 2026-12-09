'''

This is the solution for the GAME - YOU Do - 04 Problem  

This program sets the active player, and displays the player whose turn is next. 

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

print("Next turn:", active_side) 
