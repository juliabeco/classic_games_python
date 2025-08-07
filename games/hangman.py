# This script is part of a hangman game that allows players to guess letters in a hidden word.
import random
from getpass import getpass  # For secure input of the secret word
from . import messages  # Importing a custom module for messages



hangman = [r'''
      +---+
      |   |
          |
          |
          |
          |
    =========''', r'''
      +---+
      |   |
      O   |
          |
          |
          |
    =========''',r'''
      +---+
      |   |
      O   |
      |   |
          |
          |
    =========''', r'''
      +---+
      |   |
      O   |
     /|   |
          |
          |
    =========''', r'''
      +---+
      |   |
      O   |
     /|\  |
          |
          |
    =========''', r'''
      +---+
      |   |
      O   |
     /|\  |
     /    |
          |
    =========''', r'''
      +---+
      |   |
      O   |
     /|\  |
     / \  |
          |
    =========''']

max_tries = len(hangman) # Maximum number of tries is the length of the hangman list



def load_words(raw_file="data/words_hangman.txt"): # raw_file is the path to the file with words
    with open(raw_file, "r", encoding="utf-8") as file: # open the file in read mode with utf-8 encoding
        lines = file.readlines() #.readlines() es un método para archivos
    words = [line.strip() for line in lines if line.strip()] # create a list of words from the file, removing whitespace and newlines
    return random.choice(words)


def display_board (board, incorrect_letters, fails):
    print(hangman[fails]) # shows the current state of the hangman

    print(f"\n Word: {''.join(board)}") # shows the progress, i.e., the underscores and the guessed letters

    print(f"\n Incorrect letters: {''.join(incorrect_letters)}") # shows the series of failed letters with spaces, thanks to join()
    print(f"\n You have: {max_tries-fails}") # shows how many attempts are left


def update_board(letter, word, board): # updates the board with the guessed letter
    previous_board = board.copy() # create a copy to check if anything changes, i.e., if it's a hit
    for i, l in enumerate(word): # iterate over each letter (l) with its index (i)
        if l == letter:
            board[i] = letter # if the letter matches, update the board at that index with the letter
                               # so that the user can see the progress

    return board != previous_board # compares the current board with the previous one


def ask_letter(used_letters):


    while True: # con el bucle sigue pidiéndonos letra hasta que sea correcta

        letter = input("Please enter a letter (or “exit” to quit the game): ").lower().strip() # todas las letras a minúsculas y quitamos espacios para minimizar errores

        if letter.lower() == "exit":
            return "exit"
        elif len(letter) != 1 or not letter.isalpha(): # check if the input is a single letter
            print("\n You have made a mistake, you can only enter one letter.")

        elif letter in used_letters: # in case the letter has already been used
            print("\n You are repeating yourself ^_^'")
        else: # if the letter is valid and not used
            return letter



def end_game(word, board): 
    if " _ " not in board: # when the word is guessed

        print(f"\n ¡Congratulations! You have guessed the word: {word}") 
        messages.print_congrats()

    else: # when the player runs out of attempts

        print(f"\n ¡Game over! Sorry, the correct word was: {word}") 
        messages.print_try()
    print("\n Thank you for playing.")



def play_vs_person():
    secret_word = getpass("Introduce la palabra que quieras que adivine tu oponente: ").lower().strip() # getpass() is used to hide the input for the secret word
    board = [" _ "] * len(secret_word) # lista para las letras que aún no hemos adivinado
    incorrect_letters = [] # lista de fallos
    fails = 0 # contador de fallos
    exit_game = False

    while " _ " in board and fails < max_tries: # this loop continues while there are still underscores in the board and the number of fails is less than max_tries
        display_board(board, incorrect_letters, fails) # shows the current state of the game
        used_letters = [l for l in board if l != " _ "] + incorrect_letters
        letter = ask_letter(board + incorrect_letters) # asks for a letter, passing the already used letters to avoid repetition

        if letter == "exit":
            exit_game = True
            print("\n Goodbye, you have closed the game. We regret to see you leave without finishing =(")
            break

        if update_board(letter, secret_word, board): # updates the board with the guessed letter
            print("\033[32m")
            print("\n¡You nail it! The letter is in the word =)")
            print("\033[0m")
        else:
            print("\033[35m")
            print("\n¡You failed! Incorrect letter =(")
            print("\033[0m")
            incorrect_letters.append(letter) # adds the incorrect letter to the list of incorrect letters
            fails += 1 # increments the number of failed attempts

    if not exit_game: # this prevents the end game message from being printed if the player simply exits the game
        end_game(secret_word, board) # when the loop ends, this function is called.
    

def play_vs_computer():
    word = load_words().lower() # call the function to load a random word from the file
    print("\n The word to guess has been selected. Good luck!")     
    board = [" _ "] * len(word) # list for the letters that have not been guessed yet
    incorrect_letters = [] # list for the incorrect letters
    fails = 0 # counts the number of failed attempts
    exit_game = False # this indicates whether the player has chosen to exit, we start with no

    while " _ " in board and fails < max_tries: # this loop continues while there are still underscores in the board and the number of fails is less than max_tries
        display_board(board, incorrect_letters, fails) # shows the current state of the game
        used_letters = [l for l in board if l != " _ "] + incorrect_letters
        letter = ask_letter(board + incorrect_letters) # asks for a letter, passing the already used letters to avoid repetition

        if word == "exit": # if the player chooses to exit the game
            exit_game = True
            print("\n Goodbye, you have closed the game. We regret to see you leave without finishing =(")
            break

        if update_board(letter, word, board): # calls the function to place the letter in its place
            print("\033[32m")
            print("\n¡You nailed it! The letter is in the word =)")
            print("\033[0m")
        else:
            print("\033[35m")
            print("\n¡You failed! Incorrect letter =(")
            print("\033[0m")
            incorrect_letters.append(letter) # adds the incorrect letter to the list of incorrect letters
            fails += 1 # increments the number of failed attempts

    if not exit_game: # this prevents the end game message from being printed if the player simply exits the game
        end_game(word, board)

