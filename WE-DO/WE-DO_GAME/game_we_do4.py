'''

This is the solution for the GAME - WE Do - 04 Problem  

This program takes the Computer's die value, and displays it as the Computer Roll. 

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