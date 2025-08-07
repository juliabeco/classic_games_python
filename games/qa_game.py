
# This script is part of the qa quiz game that selects random questions from a predefined set and
#  selects the appropriate difficulty level.


import random
from . import messages  # Importing a custom module for messages
import json


# Importing the questions from a JSON file
with open("data/easy_questions_options.json", "r", encoding="utf-8") as f:
    easy_questions_options = json.load(f)  # Load the easy questions from the JSON file
with open("data/hard_questions_answers.json", "r", encoding="utf-8") as f:
    hard_questions_answers = json.load(f)  # Load the hard questions from the JSON file


# Function to select a random question from the dictionary and ensure it hasn't been asked before
# This function maintains a set of asked questions to avoid repetition during the game.

asked_questions = set()  
def select_question(questions):
    question = random.choice(list(questions.keys()))        #Select random question from the dictionary
    while question in asked_questions:                 #While the question is already in the set
        question = random.choice(list(questions.keys()))
    asked_questions.add(question)                      #Add the question to the set
    answer = questions[question]                         #save the answer
    return question, answer                              #dreturn the question and answer


# Function to play the easy level of the quiz game

def play_easy():
    print("Let´s start this! \n")
    print("\033[95m")
    print("""
          
███████  █████  ███████ ██    ██      ██████  ███████  █████  ███████ ██    ██     
██      ██   ██ ██       ██  ██       ██   ██ ██      ██   ██ ██       ██  ██       
█████   ███████ ███████   ████  █████ ██████  █████   ███████ ███████   ████         
██      ██   ██      ██    ██         ██      ██      ██   ██      ██    ██            
███████ ██   ██ ███████    ██         ██      ███████ ██   ██ ███████    ██        
    

                    ███    ███  ██████  ██████  ███████                     
                    ████  ████ ██    ██ ██   ██ ██     
                    ██ ████ ██ ██    ██ ██   ██ █████ 
                    ██  ██  ██ ██    ██ ██   ██ ██  
                    ██      ██  ██████  ██████  ███████  
          """)                                                                            
    print("\033[0m") 
    print("Let's review the rules:")
    print("Remember that you have 3 attempts to answer each question.")
    print("Answer correctly to 5 questions to win or answer incorrectly to 3 questions to lose.")
    print("Good luck!")
    print("=========================================================================================================================================")
    
    corrects = 0
    incorrects = 0 
    while corrects < 5 or incorrects == 3:
        tries = 0
        if incorrects == 3:
            print("\n Sorry!. You have reached the maximum number of incorrect answers. Game over.")
            messages.print_try()
            break
        question, answer = select_question(easy_questions_options)
        print("\033[1m")  # Cambiar a negrita
        print(question)
        print("\033[0m")  # Resetear estilo
        answer_player = input("Your answer: ")
        if answer_player.lower() == "exit":
            print("Thanks for playing. See you next time!")
            break
        if answer_player.lower() == answer.lower():
            messages.print_right()
            corrects += 1
        else:
            #tries += 1
            while tries < 2 and answer_player.lower() != answer.lower():
                print("\033[35m")
                print("\nWrong answer. Try again.")
                print("\033[0m")
                answer_player = input("Your answer: ")
                tries += 1
            incorrects += 1
            messages.print_wrong()
            print(f"The right answer is:{answer}")
            if answer_player.lower() == "exit":
                print("Thanks for playing. See you next time!")
                break
            
        print(f"Right answers: {corrects}, Wrong answers: {incorrects}")
        if corrects == 5:
            print("\n¡You won!")
            messages.print_congrats()
                                   



# Function to play the hard level of the quiz game
def play_hard():
    print("Let´s start this! \n")
    print("\033[93m")
    print("""
          
██   ██  █████  ██████  ██████       ██████  ██████  ███    ██ ███████ ██ ██████  ███████ ███    ██ ████████     
██   ██ ██   ██ ██   ██ ██   ██     ██      ██    ██ ████   ██ ██      ██ ██   ██ ██      ████   ██    ██            
███████ ███████ ██████  ██   ██     ██      ██    ██ ██ ██  ██ █████   ██ ██   ██ █████   ██ ██  ██    ██           
██   ██ ██   ██ ██   ██ ██   ██     ██      ██    ██ ██  ██ ██ ██      ██ ██   ██ ██      ██  ██ ██    ██            
██   ██ ██   ██ ██   ██ ██████       ██████  ██████  ██   ████ ██      ██ ██████  ███████ ██   ████    ██       
                                                                                                                                                     

                                ███    ███  ██████  ██████  ███████                     
                                ████  ████ ██    ██ ██   ██ ██     
                                ██ ████ ██ ██    ██ ██   ██ █████ 
                                ██  ██  ██ ██    ██ ██   ██ ██  
                                ██      ██  ██████  ██████  ███████                                                                                                                                                       
    """)                                                                            
    print("\033[0m")     

    print("Let's review the rules:")

                                                                                  
    print("Remember that you have 3 attempts to answer each question.")
    print("Answer correctly to 5 questions to win or answer incorrectly to 3 questions to lose.")
    print("Good luck!")
    print("=========================================================================================================================================")
    corrects = 0
    incorrects = 0 
    while corrects < 5 or incorrects == 3:
        tries = 0
        if incorrects == 3:
            print("\nSorry!. You have reached the maximum number of incorrect answers. Game over.")
            messages.print_try()
            break
        question, answer = select_question(hard_questions_answers)   # Select a random question and its answer
        print("\033[1m")  # Bold text for the question
        print(question)
        print("\033[0m")  # Resetear estilo
        answer_player = input("Your answer: ")
        if answer_player.lower() == "exit":
            print("\nThanks for playing. See you next time!")
            break
        if answer_player.lower() == answer.lower():
            messages.print_right()
            corrects += 1
        else:
            #tries += 1
            while tries < 2 and answer_player.lower() != answer.lower():
                print("\033[35m")
                print("\nWrong answer. Try again.")
                print("\033[0m")
                answer_player = input("Your answer: ")
                tries += 1
            incorrects += 1
            messages.print_wrong()
            print(f"\nThe right answer is:{answer}")
            if answer_player.lower() == "exit":
                print("\nThanks for playing. See you next time!")
                break
            
        print(f"\nRight answers: {corrects}, Wrong answers: {incorrects}")
        if corrects == 5:
            print("\n¡You won!")
            messages.print_congrats()
                                                                                                    




 # Function to select the game level
def game_level():
    level = input("Select dificulty level (1 or 2)\n"
                "1. Easy: different options are shown\n"
                "2. Hard: the correct answer is given directly\n"
                "Type 'exit' to end the game: ").lower()
    
    
    if level == "1":
        play_easy()           # Here we call the specific function for easy mode
    elif level == "2":
        play_hard()          # Here we call the specific function for hard mode
    elif level == "exit":
        print("Thanks for playing. See you next time!")
    else:
        print("Sorry, that's not an option. Please, choose 1 or 2")



def play_quiz_qa():
    messages.welcome_qa()
    game_level()