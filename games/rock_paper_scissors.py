# this script is part of the classic_games_python repository , for the rock, paper, scissors game.

import random
# Importing custom messages module
from . import messages




winning_score = 3




# Function to get the player's choice
def get_player_choice():
    options = ["rock", "paper", "scissors", "exit"]
    choice = input("Choose rock, paper, scissors or type 'exit' to quit the game: ").lower()
    while choice not in options:
        print("Invalid option. Please try again.")
        choice = input("Choose rock, paper, scissors or 'exit': ").lower()
    return choice




# Function to determine the winner of the round
def determine_winner(player, computer):
    if player == computer:
        return "draw"
    elif (
        (player == "rock" and computer == "scissors") or
        (player == "scissors" and computer == "paper") or
        (player == "paper" and computer == "rock")
    ):
        return "player"
    else:
        return "computer"


# Main game function
def play_rps():
    player_score = 0
    computer_score = 0

    # We generate a "while" loop to keep track of each player's points and continue the game until the target score is reached.
    print("\n--- Let's get started! ---")
    messages.welcome_rps()  # Call the welcome function for the Rock, Paper, Scissors game
    while player_score < winning_score and computer_score < winning_score:
        print("\n--- New Round ---")
        print(f"Points -> Player: {player_score} | Computer: {computer_score}")

        player = get_player_choice()

        if player == "exit":
            print("You have exited the game. See you next time!")
            break

        computer = random.choice(["rock", "paper", "scissors"])
        print(f"The computer chose: {computer}")

        winner = determine_winner(player, computer)

        if winner == "player":
            print("\033[1m")
            print("\033[32m")
            print("¡You won this round!")
            print("\033[0m")
            player_score += 1

        elif winner == "computer":
            print("\033[1m")
            print("\033[33m")
            print("The computer won this round.")
            print("\033[0m")
            computer_score += 1

        else:
            print("\033[1m")
            print("\033[34m")
            print("¡It's a draw!")
            print("\033[0m")

# Show final scores and congratulate the winner
    if player_score == winning_score:
            print("\n=== Game Over ===")
            messages.print_congrats()
            print("You won the game. 🎉")

    if computer_score == winning_score:
            print("\n=== Game Over ===")
            messages.print_ohwell()
            print("The computer won the game. 😢")
