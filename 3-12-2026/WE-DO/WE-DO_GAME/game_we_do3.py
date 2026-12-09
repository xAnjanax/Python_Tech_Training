'''

This is the solution for the GAME - WE Do - 03 Problem  

This program initializes the player position to 0. 
This program also takes the Player's die value, and displays it as the Player Roll. 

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
