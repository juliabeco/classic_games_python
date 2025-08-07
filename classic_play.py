# classic_play.py
"""This module contains the function to play classic games such as Rock, Paper, Scissors, Hangman, and a Quiz game (Q&A)."""

# import necessary libraries

import time

# import custom modules
from games import messages, hangman, qa_game, rock_paper_scissors as rps


# If you want to reload a module after making changes to it, uncomment the following lines:

import importlib
from games import messages, hangman, qa_game, rock_paper_scissors
importlib.reload(messages)
importlib.reload(hangman)
importlib.reload(qa_game)
importlib.reload(rock_paper_scissors)


# -------------------------------------------

# Function to play the three games

def classic_play():
    """
    This function allows the user to select and play classic games.
    After each game, the user can choose to play again or exit.
    """
    messages.welcome_classic_games()  # Display welcome message
    time.sleep(1)  # Pause for 1 second
    playing = True  # Initialize playing variable to True

    while playing:
        play = input (
            "\nWhat classic game would you like to play?\n"
            "1 = Rock, Paper, Scissors\n"
            "2 = Hangman\n"
            "3 = Quiz game (Q&A)\n"
            "Enter your choice (1, 2, 3): "
        ).strip()

        if play == "1":
            #print(messages.welcome_rps())  # Display welcome message for Rock, Paper, Scissors
            rps.play_rps()  # Call the Rock, Paper, Scissors game function


        elif play == "2":
            messages.welcome_h()
            h_game_mode = input("Choose mode: 1 = person vs person, 2 = person vs computer: ").strip()  # Ask user to choose game mode
            
            
            if h_game_mode == "1":
                hangman.play_vs_person()  # person vs person mode
                
            elif h_game_mode == "2":
                hangman.play_vs_computer()  # person vs computer mode
                
            else:
                print("Invalid option. Please try again.")  # Handle invalid input


        elif play == "3":
            qa_game.play_quiz_qa()  # Call the quiz game function

        else:
            print("Invalid option. Please try again.")  # Handle invalid input
        
        # Ask if the user wants to play another game
        again = input("\nDo you want to play another game? (yes / no): ").strip().lower()
        if again not in ("yes", "y"):
            print("\nThanks for playing Classic Games! Goodbye. 👋")
            playing = False
