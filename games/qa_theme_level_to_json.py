# This script converts a dictionary of questions and answers into a JSON file format.
# It is designed to handle two levels of difficulty: easy and hard questions (with and without options).



#import libraries

import json



#THEME: FEMALE ARTISTS IN MUSIC

# Create a dictionary to store questions and answers

#Level 1: Easy
# This dictionary contains questions as keys with options and their corresponding answers as values.

easy_questions_options ={
  "Who was the first woman inducted into the Rock and Roll Hall of Fame?\nA) Aretha Franklin\nB) Janis Joplin\nC) Tina Turner\nD) Patti Smith": "A",
  "Who is the most streamed female artist in Spotify history (as of 2023)?\nA) Taylor Swift\nB) Ariana Grande\nC) Billie Eilish\nD) Rihanna": "A",
  "Which singer performs the song 'All I Want for Christmas Is You'?\nA) Nicki Minaj\nB) Celine Dion\nC) Mariah Carey\nD) Whitney Houston": "C",
  "Which Chilean singer is known for the song 'Tu falta de querer' and her emotional and raw style?\nA) Ana Tijoux\nB) Mon Laferte\nC) Denise Rosenthal\nD) Francisca Valenzuela": "B",
  "Which singer was the first Black woman to win an Oscar for Best Actress?\nA) Diana Ross\nB) Jennifer Hudson\nC) Whitney Houston\nD) Halle Berry": "D",
  "Which Spanish artist won the Latin Grammy for Best New Artist in 2022?\nA) Rigoberta Bandini\nB) Guitarricadelafuente\nC) Rosalía\nD) Silvana Estrada": "D",
  "Which Latina artist is known as 'The Queen of Tex-Mex'?\nA) Paulina Rubio\nB) Selena Quintanilla\nC) Thalía\nD) Jenni Rivera": "B",
  "Which pop artist became famous for her pin-up aesthetic and songs like 'I Kissed a Girl'?\nA) Lady Gaga\nB) Katy Perry\nC) Meghan Trainor\nD) Christina Aguilera": "B",
  "Which flamenco-pop singer popularized the song 'Tú me dejaste de querer' alongside C. Tangana?\nA) Rosalía\nB) La Húngara\nC) India Martínez\nD) Mala Rodríguez": "B",
  "Which woman is considered one of the pioneers of punk rock with her band The Slits?\nA) Debbie Harry\nB) Siouxsie Sioux\nC) Ari Up\nD) Joan Jett": "C",
  "Which jazz pioneer is known as 'The First Lady of Song'?\nA) Billie Holiday\nB) Ella Fitzgerald\nC) Nina Simone\nD) Sarah Vaughan": "B",
  "Which artist is known for her futuristic aesthetic and the hit single 'Say So'?\nA) SZA\nB) Doja Cat\nC) Megan Thee Stallion\nD) Normani": "B",
  "Which African-American singer is considered a soul icon and a civil rights activist?\nA) Aretha Franklin\nB) Nina Simone\nC) Diana Ross\nD) Whitney Houston": "B",
  "Which Argentine artist gained global recognition with her single 'Disciplina' and her album 'Cupido'?\nA) TINI\nB) Cazzu\nC) Nathy Peluso\nD) Lali": "D",
  "Which singer released the hit 'good 4 u', becoming one of the biggest pop revelations of 2021?\nA) Billie Eilish\nB) Olivia Rodrigo\nC) Sabrina Carpenter\nD) Tate McRae": "B",
  "Which singer was the first Black woman to headline Coachella (2018)?\nA) Nicki Minaj\nB) Rihanna\nC) Beyoncé\nD) SZA": "C",
  "Which artist released the album 'Born to Die' and is known for her melancholic and cinematic style?\nA) Lorde\nB) Lana Del Rey\nC) Norah Jones\nD) Jorja Smith": "B",
  "Who is the singer behind 'Truth Hurts' and promotes empowerment and body acceptance?\nA) Cardi B\nB) Lizzo\nC) Megan Thee Stallion\nD) Doja Cat": "B",
  "Which singer was the first woman to receive the Latin Grammy Person of the Year award (in 2011)?\nA) Gloria Estefan\nB) Mercedes Sosa\nC) Shakira\nD) Celia Cruz": "B",
  "Who was the youngest singer to debut at number 1 on the Billboard Hot 100 with her first single 'Your Love'?\nA) Doja Cat\nB) Nicki Minaj\nC) Britney Spears\nD) Cardi B": "B",
  "Which singer won the Grammy for Best Pop Vocal Album in 2019 for 'Sweetener'?\nA) Ariana Grande\nB) Lady Gaga\nC) Dua Lipa\nD) Taylor Swift": "A",
  "Which American singer is known for her powerful live performances and the anthem 'Just Give Me a Reason'?\nA) Adele\nB) P!nk\nC) Christina Aguilera\nD) Kelly Clarkson": "B",
  "Who was the most streamed artist on Spotify in 2024 for the second year in a row?\nA) Billie Eilish\nB) Dua Lipa\nC) Taylor Swift\nD) Olivia Rodrigo": "C",
  "Which song was the most streamed globally in 2024?\nA) Flowers\nB) Espresso\nC) Anti-Hero\nD) Despechá": "B",
  "Who sings the viral dance song from the 'Wednesday' (Merlina) series?\nA) Doja Cat\nB) Billie Eilish\nC) Lady Gaga\nD) Megan Thee Stallion": "C",
  "What is the name of the Rosalía album that revolutionized the music world?\nA) El Mal Querer\nB) Motomami\nC) Saoko\nD) Linda": "B",
  "Who is the singer of the songs 'Suerte', 'Inevitable', and 'La Tortura'?\nA) Shakira\nB) Paulina Rubio\nC) Thalía\nD) Ana Gabriel": "A",
  "Which singer and actress won her first Grammy for the song 'Flowers'?\nA) Miley Cyrus\nB) Selena Gomez\nC) Demi Lovato\nD) Sabrina Carpenter": "A",
  "Which artist began by uploading songs to SoundCloud with her brother and stood out with 'Ocean Eyes'?\nA) Billie Eilish\nB) Olivia Rodrigo\nC) Lorde\nD) Gracie Abrams": "A",
  "Who are considered the queen and princess of global pop?\nA) Madonna and Britney Spears\nB) Beyoncé and Rihanna\nC) Mariah Carey and Ariana Grande\nD) Lady Gaga and Taylor Swift": "A",
  "Which tour became the highest-grossing in history, generating $2 billion?\nA) Renaissance World Tour\nB) Future Nostalgia Tour\nC) The Eras Tour\nD) Chromatica Ball": "C",
  "Which is considered the most popular girl group of all time?\nA) Destiny’s Child\nB) Spice Girls\nC) BLACKPINK\nD) Little Mix": "B",
  "Which artist was the first to fill Madrid's Santiago Bernabéu Stadium four times in a row?\nA) Rosalía\nB) Karol G\nC) Shakira\nD) Aitana": "B",
  "Which singer released the iconic album 'Jagged Little Pill', including songs like 'You Oughta Know' and 'Ironic'?\nA) Alanis Morissette\nB) Avril Lavigne\nC) Fiona Apple\nD) Jewel": "A",
  "Who is the lead vocalist of the band Paramore, known for songs like 'Misery Business' and 'Still Into You'?\nA) Hayley Williams\nB) Gwen Stefani\nC) Florence Welch\nD) Amy Lee": "A",
  "Which artist released the 2023 album 'The Rise and Fall of a Midwest Princess' and was considered a breakthrough in alt-pop?\nA) Chappell Roan\nB) Tate McRae\nC) Gracie Abrams\nD) Maggie Rogers": "A",
  "Which South Korean girl group released the hit 'How You Like That' and is one of the top representatives of global K-pop?\nA) Red Velvet\nB) BLACKPINK\nC) Twice\nD) NewJeans": "B"
}


#Level 2: Hard
# This dictionary contains questions as keys without options and their corresponding answers as values.

hard_questions_answers = {
    "Which singer was the first woman to win the Latin Grammy Person of the Year award (in 2011)?": "Mercedes Sosa",
    "Who was the youngest singer to debut at number 1 on the Billboard Hot 100 with her debut single 'Your Love'?": "Nicki Minaj",
    "Which singer won the Grammy for Best Pop Vocal Album in 2019 for 'Sweetener'?": "Ariana Grande",
    "Which American singer is known for her powerful live performances and the anthem 'Just Give Me a Reason'?": "Pink",
    "Who was the most streamed female artist on Spotify in 2024 for the second year in a row?": "Taylor Swift",
    "What was the most streamed song globally in 2024?": "Espresso",
    "Whose song is featured in the viral dance from the series 'Wednesday'?": "Lady Gaga",
    "What is the name of Rosalía's album that revolutionized the music world?": "Motomami",
    "Which singer is known for the songs 'Suerte', 'Inevitable', 'La Tortura'?": "Shakira",
    "Which singer and actress won her first Grammy for the song 'Flowers'?": "Miley Cyrus",
    "Which artist started uploading songs to SoundCloud with her brother and stood out with 'Ocean Eyes'?": "Billie Eilish",
    "Who are considered the queen and princess of global pop?": "Madonna and Britney Spears",
    "Which tour has been the most lucrative in history, grossing $2 billion?": "The Eras Tour",
    "Which is considered the most popular girl group of all time?": "Spice Girls",
    "Which artist was the first to fill the Santiago Bernabéu Stadium in Madrid four consecutive times?": "Karol G",
    "Which singer released the iconic album 'Jagged Little Pill', including hits like 'You Oughta Know' and 'Ironic'?": "Alanis Morissette",
    "Who is the lead vocalist of the band Paramore, known for songs like 'Misery Business' and 'Still Into You'?": "Hayley Williams",
    "Which artist released the album 'The Rise and Fall of a Midwest Princess' in 2023 and was considered an alternative pop revelation?": "Chappell Roan",
    "Which South Korean girl group released the hit 'How You Like That' and became one of the top K-pop acts worldwide?": "BLACKPINK",
    "Which singer performed 'Truth Hurts' and promotes empowerment and body acceptance through her music?": "Lizzo",
    "Which artist released the album 'Born to Die' and is known for her melancholic and cinematic style?": "Lana Del Rey",
    "Which singer was the first African-American woman to headline the Coachella festival (2018)?": "Beyoncé",
    "Which singer released the hit 'good 4 u', becoming one of the biggest pop revelations of 2021?": "Olivia Rodrigo",
    "Who was the first woman inducted into the Rock and Roll Hall of Fame?": "Aretha Franklin",
    "Who is the most streamed female artist in Spotify history (up to 2023)?": "Taylor Swift",
    "Which singer performs the song 'All I Want for Christmas Is You'?": "Mariah Carey",
    "Which Chilean singer is known for her song 'Tu falta de querer' and her emotional, heart-wrenching style?": "Mon Laferte",
    "Which singer was the first Black woman to win an Oscar for Best Actress?": "Halle Berry",
    "Which Spanish artist won the Latin Grammy for Best New Artist in 2022?": "Silvana Estrada",
    "Which Latin artist is known as 'The Queen of Tex-Mex'?": "Selena Quintanilla",
    "Which pop artist became famous for her pin-up aesthetic and songs like 'I Kissed a Girl'?": "Katy Perry",
    "Who is the flamenco-pop singer who popularized the song 'Tú me dejaste de querer' with C. Tangana?": "La Húngara",
    "Which woman is considered a punk rock pioneer with her band The Slits?": "Ari Up",
    "Which jazz pioneer is known as 'The First Lady of Song'?": "Ella Fitzgerald",
    "Which artist is known for her futuristic aesthetic and the single 'Say So'?": "Doja Cat",
    "Which African-American singer is considered a soul icon and a civil rights activist?": "Nina Simone",
    "Which Argentine artist gained worldwide recognition with her single 'Disciplina' and her album 'Cupido'?": "Lali"
}






# Function to convert the dictionary level 1 to JSON format and save it to a file

def convert_to_json(easy_questions_options):
    """
    Converts the easy questions dictionary to JSON format and save it.
    """
    with open("easy_questions_options.json", "w", encoding="utf-8") as f:
        json.dump(easy_questions_options, f, ensure_ascii=False, indent=2)
    print("Easy questions with options saved to 'easy_questions_options.json'.")


# Function to convert the dictionary level 2 to JSON format and save it to a file
def convert_to_json_hard(hard_questions_answers):   
    """
    Converts the hard questions dictionary to JSON format and save it.
    """
    with open("hard_questions_answers.json", "w", encoding="utf-8") as f:
        json.dump(hard_questions_answers, f, ensure_ascii=False, indent=2)
    print("Hard questions without options saved to 'hard_questions_answers.json'.")

