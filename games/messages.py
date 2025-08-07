# Messages Functions
# This file contains functions to handle messages in the application.

import random
import time




def welcome_classic_games():
    """
    Displays a welcome message for the classic games.
    """
    print("Welcome to Classic Games!")
    time.sleep(1)
    print(
    """
        ██     ██ ███████ ██       ██████  ██████  ███    ███ ███████     ████████  ██████  
        ██     ██ ██      ██      ██      ██    ██ ████  ████ ██             ██    ██    ██ 
        ██  █  ██ █████   ██      ██      ██    ██ ██ ████ ██ █████          ██    ██    ██ 
        ██ ███ ██ ██      ██      ██      ██    ██ ██  ██  ██ ██             ██    ██    ██ 
         ███ ███  ███████ ███████  ██████  ██████  ██      ██ ███████        ██     ██████  
                                                                                            

 ██████ ██       █████  ███████ ███████ ██  ██████      ██████   █████  ███    ███ ███████ ███████ 
██      ██      ██   ██ ██      ██      ██ ██          ██       ██   ██ ████  ████ ██      ██      
██      ██      ███████ ███████ ███████ ██ ██          ██   ███ ███████ ██ ████ ██ █████   ███████ 
██      ██      ██   ██      ██      ██ ██ ██          ██    ██ ██   ██ ██  ██  ██ ██           ██ 
 ██████ ███████ ██   ██ ███████ ███████ ██  ██████      ██████  ██   ██ ██      ██ ███████ ███████ 
        """)    
                      
    time.sleep(1)
    print("This is a collection of classic games that you can play.\n")
    time.sleep(1)
    print("You can play:")
    time.sleep(1)   
    print("-- Quiz Game: A fun quiz game where you can test your knowledge on various topics.")
    time.sleep(1)   
    print("-- Rock, Paper, Scissors: A classic game where you can play against the computer.")
    time.sleep(1)
    print("-- Hangman: A word guessing game where you can guess the letters of a hidden word.")
    time.sleep(1)
    print("Let's start!\n")



def welcome_h():
        """Display a welcome message and the rules for the Hangman game."""
        print("Let´s have fun \n ")
        print("\033[96m")  # Change text color to cyan
        print(""" 
              
████████ ██   ██ ███████     ██   ██  █████  ███    ██  ██████  ███    ███  █████  ███    ██ 
   ██    ██   ██ ██          ██   ██ ██   ██ ████   ██ ██       ████  ████ ██   ██ ████   ██ 
   ██    ███████ █████       ███████ ███████ ██ ██  ██ ██   ███ ██ ████ ██ ███████ ██ ██  ██ 
   ██    ██   ██ ██          ██   ██ ██   ██ ██  ██ ██ ██    ██ ██  ██  ██ ██   ██ ██  ██ ██ 
   ██    ██   ██ ███████     ██   ██ ██   ██ ██   ████  ██████  ██      ██ ██   ██ ██   ████ 
                                                                                             
                                                                                             
                                                                                              
        """)
        print("\033[0m")  # Reset color


        print("\033[1m Rules:\033[0m")
        
        print("\n- One player or the computer, depending on your choice, selects a secret word and draws a blank for each letter of the word.")
        print("- The guessing player tries to guess letters to complete the word.")
        print("- If the guessing player correctly guesses a letter, it is revealed in its correct position.")
        print("- If the guessing player guesses incorrectly, a part of the body is drawn on the gallows.")
        print("- The goal of the guessing player is to guess the word before the full hangman drawing is completed.")
        print("=========================================================================================================================================")



def welcome_qa():
    """Display a welcome message and the rules for the Quiz game."""
    print("Let´s have fun \n ")
    print("\033[96m")  # Change text color to cyan
    print(""" 
     ██████  ██    ██ ██ ███████      ██████   █████  ███    ███ ███████ 
    ██    ██ ██    ██ ██    ███      ██       ██   ██ ████  ████ ██      
    ██    ██ ██    ██ ██   ███       ██   ███ ███████ ██ ████ ██ █████   
    ██ ▄▄ ██ ██    ██ ██  ███        ██    ██ ██   ██ ██  ██  ██ ██      
     ██████   ██████  ██ ███████      ██████  ██   ██ ██      ██ ███████ 
        ▀▀                                                               
    """)   
    print("\033[0m")  # Reset color
    
    print("\033[1m Rules:\033[0m")
    print(""" 
    """)
    print("- Answer the questions correctly to earn points.")
    print("- Each correct answer gives you one point.")
    print("- The player has 3 attempts to answer each question correctly.")
    print("- The game ends when you reach 5 points or answer 3 questions incorrectly.")
    print("- Have fun and learn about women in music!\n")
    print("\033[1m ¡Good luck!\033[0m")
    print("=========================================================================================================================================")
    



def welcome_rps():
    """Display a welcome message and the rules for the Rock, Paper, Scissors game."""
    print("Let´s have fun \n ")
    print("\033[96m")  # Change text color to cyan
    print(""" 
    ██████   ██████   ██████ ██   ██        ██████   █████  ██████  ███████ ██████         ███████  ██████ ██ ███████ ███████  ██████  ██████  ███████ 
    ██   ██ ██    ██ ██      ██  ██         ██   ██ ██   ██ ██   ██ ██      ██   ██        ██      ██      ██ ██      ██      ██    ██ ██   ██ ██      
    ██████  ██    ██ ██      █████          ██████  ███████ ██████  █████   ██████         ███████ ██      ██ ███████ ███████ ██    ██ ██████  ███████ 
    ██   ██ ██    ██ ██      ██  ██         ██      ██   ██ ██      ██      ██   ██             ██ ██      ██      ██      ██ ██    ██ ██   ██      ██ 
    ██   ██  ██████   ██████ ██   ██ ▄█     ██      ██   ██ ██      ███████ ██   ██ ▄█     ███████  ██████ ██ ███████ ███████  ██████  ██   ██ ███████ 
    """)
    print("\033[0m")  # Reset color
    print("\033[1m Rules:\033[0m")


    print("\n- This is a two-player game.")
    print("- Each player chooses one of the three options: Rock, Paper, or Scissors.")  
    print("- The rules to determine the winner are: ")
    print("- Rock beats Scissors.")     
    print("- Scissors beats Paper.")
    print("- Paper beats Rock.")
    print("- The player who wins a round gets a point.")
    print("- The game continues until one player has accumulated 3 points, becoming the winner.")
    print("=========================================================================================================================================")
    print("\033[1m ¡Have fun playing!\033[0m")


def print_confetti():
    """Print a confetti animation."""
    for _ in range(5):
        print(" " + random.choice(['*', '+', '•', '#', '☆', '✿']) + "    " +
              random.choice(['*', '+', '•', '#', '☆', '✿']) + "    " +
              random.choice(['*', '+', '•', '#', '☆', '✿']) * 2 + "     " +
              random.choice(['*', '+', '•', '#', '☆', '✿']) + " " +
              random.choice(['*', '+', '•', '#', '☆', '✿']) * 2 + "   " +
              random.choice(['*', '+', '•', '#', '☆', '✿']) + "   " +
              random.choice(['*', '+', '•', '#', '☆', '✿']) + "   " +
              random.choice(['*', '+', '•', '#', '☆', '✿']) * 2 + "   " +
              random.choice(['*', '+', '•', '#', '☆', '✿']) + "    " +
              random.choice(['*', '+', '•', '#', '☆', '✿']) + "   " +
              random.choice(['*', '+', '•', '#', '☆', '✿']) * 2 + "   " +
              random.choice(['*', '+', '•', '#', '☆', '✿']) + "    " +
              random.choice(['*', '+', '•', '#', '☆', '✿']) + "   " +
              random.choice(['*', '+', '•', '#', '☆', '✿']) * 2 + "   " +
              random.choice(['*', '+', '•', '#', '☆', '✿']))
        time.sleep(0.1)


def print_rain():
    """Print a rain animation."""
    for _ in range(5):
        print(" " + random.choice(['.', "'", '`', '·', ':']) * random.randint(1, 2) + "    " +
              random.choice(['.', "'", '`', '·', ':']) + "    " +
              random.choice(['.', "'", '`', '·', ':']) * 2 + "     " +
              random.choice(['.', "'", '`', '·', ':']) + " " +
              random.choice(['.', "'", '`', '·', ':']) * 2 + "   " +
              random.choice(['.', "'", '`', '·', ':']) + "   " +
              random.choice(['.', "'", '`', '·', ':']) + "   " +
              random.choice(['.', "'", '`', '·', ':']) * 2 + "   " +
              random.choice(['.', "'", '`', '·', ':']) + "    " +
              random.choice(['.', "'", '`', '·', ':']) + "   " +
              random.choice(['.', "'", '`', '·', ':']) * 2 + "   " +
              random.choice(['.', "'", '`', '·', ':']) + "    " +
              random.choice(['.', "'", '`', '·', ':']) + "    " +
              random.choice(['.', "'", '`', '·', ':']) + "   " +
              random.choice(['.', "'", '`', '·', ':']) * 2 + "   " +
              random.choice(['.', "'", '`', '·', ':']) + "   " +
              random.choice(['.', "'", '`', '·', ':']) * 2 + "   " +
              random.choice(['.', "'", '`', '·', ':']))
        time.sleep(0.1)


def print_congrats():
    """Print a congratulatory message with confetti."""
    print_confetti()
    print("\033[32m") 
    print(random.choice([
        """
 ██████  ██████  ███    ██  ██████  ██████   █████  ████████ ██    ██ ██       █████  ████████ ██  ██████  ███    ██ ███████ 
██      ██    ██ ████   ██ ██       ██   ██ ██   ██    ██    ██    ██ ██      ██   ██    ██    ██ ██    ██ ████   ██ ██      
██      ██    ██ ██ ██  ██ ██   ███ ██████  ███████    ██    ██    ██ ██      ███████    ██    ██ ██    ██ ██ ██  ██ ███████ 
██      ██    ██ ██  ██ ██ ██    ██ ██   ██ ██   ██    ██    ██    ██ ██      ██   ██    ██    ██ ██    ██ ██  ██ ██      ██ 
 ██████  ██████  ██   ████  ██████  ██   ██ ██   ██    ██     ██████  ███████ ██   ██    ██    ██  ██████  ██   ████ ███████ 
                                                                                                                             """,
        """  
██     ██ ███████ ██      ██          ██████   ██████  ███    ██ ███████ 
██     ██ ██      ██      ██          ██   ██ ██    ██ ████   ██ ██      
██  █  ██ █████   ██      ██          ██   ██ ██    ██ ██ ██  ██ █████   
██ ███ ██ ██      ██      ██          ██   ██ ██    ██ ██  ██ ██ ██      
 ███ ███  ███████ ███████ ███████     ██████   ██████  ██   ████ ███████ 
                                                                         
                                                                         
"""
    ]))
    print("\033[0m")  
    print_confetti()


def print_try():
    """Print a message indicating the player did not answer correctly and inviting to try again."""
    print_rain()
    print("\033[35m") 
    print("""
          
████████ ██████  ██    ██      █████   ██████   █████  ██ ███    ██ 
   ██    ██   ██  ██  ██      ██   ██ ██       ██   ██ ██ ████   ██ 
   ██    ██████    ████       ███████ ██   ███ ███████ ██ ██ ██  ██ 
   ██    ██   ██    ██        ██   ██ ██    ██ ██   ██ ██ ██  ██ ██ 
   ██    ██   ██    ██        ██   ██  ██████  ██   ██ ██ ██   ████                                                                                                                                
                 """)                                                                                    
    print("\033[0m")  
    print_rain()


def print_ohwell():
    """Print a message indicating the player did not win and inviting to try again."""
    print_rain()
    print("\033[35m") 
    print("""
 ██████  ██   ██        ██     ██ ███████ ██      ██      
██    ██ ██   ██        ██     ██ ██      ██      ██      
██    ██ ███████        ██  █  ██ █████   ██      ██      
██    ██ ██   ██        ██ ███ ██ ██      ██      ██      
 ██████  ██   ██ ▄█      ███ ███  ███████ ███████ ███████                                                                                                                                                                                   
            """)
    print("\033[0m")  
    print_rain()



def print_right():
    """Print a congratulatory message for a correct answer."""
    print_confetti()
    print("\033[92m") # change to green
    print(random.choice([
""" 
████████ ██   ██  █████  ████████ ███████     ██████  ██  ██████  ██   ██ ████████ 
   ██    ██   ██ ██   ██    ██    ██          ██   ██ ██ ██       ██   ██    ██    
   ██    ███████ ███████    ██    ███████     ██████  ██ ██   ███ ███████    ██    
   ██    ██   ██ ██   ██    ██         ██     ██   ██ ██ ██    ██ ██   ██    ██    
   ██    ██   ██ ██   ██    ██    ███████     ██   ██ ██  ██████  ██   ██    ██    
                                                                                   
                                                                                   """,
"""
██    ██  ██████  ██    ██      ██████   ██████  ████████     ██ ████████ ██ 
 ██  ██  ██    ██ ██    ██     ██       ██    ██    ██        ██    ██    ██ 
  ████   ██    ██ ██    ██     ██   ███ ██    ██    ██        ██    ██    ██ 
   ██    ██    ██ ██    ██     ██    ██ ██    ██    ██        ██    ██       
   ██     ██████   ██████       ██████   ██████     ██        ██    ██    ██ 
                                                                             
                                                                             """,
""" 
 ██████  ██████  ██████  ██████  ███████  ██████ ████████ ██ 
██      ██    ██ ██   ██ ██   ██ ██      ██         ██    ██ 
██      ██    ██ ██████  ██████  █████   ██         ██    ██ 
██      ██    ██ ██   ██ ██   ██ ██      ██         ██       
 ██████  ██████  ██   ██ ██   ██ ███████  ██████    ██    ██ 
                                                             
                                                             """                                                                                                                                                              

    ]))
    print("\033[0m")  # Resetear color
    print_confetti()


def print_wrong():
    """Print a message indicating the player did not answer correctly."""
    print_rain()
    print("\033[91m")  # change to red
    print(random.choice([
        """
██ ███    ██  ██████  ██████  ██████  ██████  ███████  ██████ ████████ ██ 
██ ████   ██ ██      ██    ██ ██   ██ ██   ██ ██      ██         ██    ██ 
██ ██ ██  ██ ██      ██    ██ ██████  ██████  █████   ██         ██    ██ 
██ ██  ██ ██ ██      ██    ██ ██   ██ ██   ██ ██      ██         ██       
██ ██   ████  ██████  ██████  ██   ██ ██   ██ ███████  ██████    ██    ██ 

""", 
        """
███    ██  ██████         ██    ██  ██████  ██    ██ ██    ██ ███████      ██████   ██████  ████████     ██ ████████     ██     ██ ██████   ██████  ███    ██  ██████     
████   ██ ██    ██         ██  ██  ██    ██ ██    ██ ██    ██ ██          ██       ██    ██    ██        ██    ██        ██     ██ ██   ██ ██    ██ ████   ██ ██          
██ ██  ██ ██    ██          ████   ██    ██ ██    ██ ██    ██ █████       ██   ███ ██    ██    ██        ██    ██        ██  █  ██ ██████  ██    ██ ██ ██  ██ ██   ███    
██  ██ ██ ██    ██           ██    ██    ██ ██    ██  ██  ██  ██          ██    ██ ██    ██    ██        ██    ██        ██ ███ ██ ██   ██ ██    ██ ██  ██ ██ ██    ██    
██   ████  ██████  ▄█        ██     ██████   ██████    ████   ███████      ██████   ██████     ██        ██    ██         ███ ███  ██   ██  ██████  ██   ████  ██████  ██ 
                                                                                                                                                                          
                                                                                                                                                                          """
    ]))
    print("\033[0m")  # Reset color
    print_rain()
