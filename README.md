# Classic Games - Python Project 🎮

Classic games are timeless activities passed down through generations.  
They have simple, easy-to-learn rules and can be adapted to different ages and cultures.  
They are a form of entertainment, fun, and enjoyment.

## 1. Rock, Paper, Scissors ✊🖐✌

This is a game where two players choose one of three options: Rock, Paper, or Scissors.  
Each option has a specific relationship: Rock beats Scissors, Scissors beats Paper, and Paper beats Rock.  
The goal is to choose the winning option against your opponent. The game is played in rounds, and the player who wins the most rounds is the winner.

## 2. Hangman 🔤

This is a word-guessing game where one player selects a word and the other guesses it letter by letter.  
The guessing player has a limited number of attempts. Each wrong guess results in a part of the hangman's body being drawn.  
If the player completes the word before the full figure is drawn, they win. Otherwise, they lose.

## 3. Quiz Game ❓🎓

This is a trivia-style game where players answer questions on a specific topic.  
The initial version is focused on "Female Artists in Music", celebrating the achievements and contributions of women in the music industry.  
There are two difficulty levels:  
- **Easy:** Players are presented with multiple-choice questions and must select the correct answer from the given options.  
- **Hard:** Players must answer the questions directly, without any options or hints.

You can easily expand the game by adding new topics or questions, as explained below.

---

## Repository Structure

```plaintext
classic-games/
├── .gitignore
├── README.md
├── classic_games.ipynb   # Jupyter Notebook for interactive play (recommended)
├── main.py               # Main script to run all games from terminal 
├── data/
│ ├── easy_questions_options.json
│ ├── hard_questions_answers.json
│ └── words_hangman.txt
├── games/
│ ├── __init__.py
│ ├── hangman.py
│ ├── messages.py
│ ├── qa_games.py
│ ├── qa_theme_level_to_json.py
│ └── rock_paper_scissors.py
└── resources/
├── image-1.png
├── image-2.png
├── ...
└── image-13.png
```

## Technologies Used

[![forthebadge made-with-python](https://ForTheBadge.com/images/badges/made-with-python.svg)](https://www.python.org/)

Python standard libraries:
- `random`
- `datetime`
- `getpass`

ASCII Art Generator:  
[Creative Fabrica ASCII Tool](https://www.creativefabrica.com/es/tools/ascii-art-generator/)

---

## How to Use

1. Clone this repository.
2. Open and run the notebook: [`classic_games.ipynb`](https://github.com/juliabeco/classic_games_python/blob/main/classic_games.ipynb)
3. Follow the instructions on the screen.

---

## Project Status

✅ Completed

---

## Screenshots

### Welcome message and game options when running the program

![alt text](resources/image-1.PNG)

### Selecting a game with interactive design

![alt text](resources/image-13.PNG)

### Rock, Paper, Scissors – instructions message

![alt text](resources/image-2.PNG)

### Rock, Paper, Scissors – example outputs

![alt text](resources/image-3.PNG)

### Quiz Game – instructions message

![alt text](resources/image-4.PNG)

### Quiz Game – Easy mode example

![alt text](resources/image-5.PNG)

### Quiz Game – Hard mode example

![alt text](resources/image-11.PNG)

### Quiz Game – example output in Easy mode

![alt text](resources/image-6.PNG)

### Quiz Game – example message when winning

![alt text](resources/image-7.PNG)

### Hangman – instructions message

![alt text](resources/image-8.PNG)

### Hangman – example outputs

![alt text](resources/image-9.PNG)

### Hangman – output when losing

![alt text](resources/image-10.PNG)

### Message when the game ends, asking to play another game or end the session

![alt text](resources/image-12.PNG)
---

###  ⭐ Adding New Topics and Questions ⭐

You can extend the quiz game with new questions or entire topics in two ways:

1. **Directly in the code:**  
   Edit the `games/qa_theme_level_to_json.py` file to add more questions to the existing topic by updating the relevant dictionaries, or create new dictionaries for additional topics.

2. **Using JSON files:**  
   Add new `.json` files to the `data/` folder, following the structure of the existing `easy_questions_options.json` or `hard_questions_answers.json` files.  
   In the future, the `games/qa_games.py` module will include an option to select from all available topics.

This flexible structure allows you to customize and expand the quiz game according to your interests.

## 💬 Notes ❕ 

This project was originally developed as a group assignment during a bootcamp.  
This version has been modified and improved individually for learning purposes and portfolio demonstration.