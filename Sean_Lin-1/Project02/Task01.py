import random   
import time

# The program collects 12 player names from the user and eliminates a random number of
# players (between 2 and 6) based on user input. Input validation ensures only valid
# entries are accepted. Players are randomly removed using Python’s random module,
# and the surviving players are displayed along with the original list. The final survivors are
# returned as a tuple.
# Lecture 10 for all python basics

# Function to randomly eliminate players
def eliminate_players(players, num_eliminated):
    for i in range(num_eliminated): # Loops from lecture 13
        # Randomly select and remove a player
        eliminated_player = players.pop(random.randrange(len(players))) # rand from lecture 12
        print(f"You have been eliminated,{eliminated_player}!")
        # Wait 30 seconds before showing next eliminated
        time.sleep(30)  # Source for countdown https://youtu.be/KseiSR0MCTI?si=2hdZiEcbqkCTSm4M
    # Return the remaining players as a tuple
    return tuple(players)   # Tuple from lecture 13
    
def main():
    print("Welcome to a elimination game!")

    players = []    # List from lecture 13
    print("Please enter the names of the 12 players!")
    # Loop to collect 12 player names
    for i in range(12):
        while True: # While from lecture 11
            name = input(f"Enter name for player {i + 1} : ")
            if name:
                players.append(name)    # Add name into list if not empty, append from lecture 13
                break
            else:
                print("Name cannot be empty.")  

    # Save a copy of the original list of players
    original_cast = players.copy()  # Source for copying lists https://www.w3schools.com/python/python_lists_copy.asp

    # Ask how many players to eliminate
    while True:
            num_eliminated = int(input("Enter the amount of players you want eliminated (2 to 6) : "))
            if 2 <= num_eliminated <= 6:
                break
            else:
                print("Please enter a number between 2 and 6.")

    # Call the function to eliminate players
    remaining = eliminate_players(players, num_eliminated)

    # Display surviving players
    print("\nSurviving players : ")
    for player in remaining:
        print(player)

    # Display original list of players
    print("\nOriginal cast : ")
    for player in original_cast:
        print(player)

if __name__ == "__main__":
    main()
