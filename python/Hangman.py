import random
status = False
words = [
    "apple", "banana", "grape", "orange", "mango",
    "peach", "cherry", "lemon", "melon", "berry",
    "table", "chair", "couch", "shelf", "desk",
    "light", "clock", "plant", "frame", "mirror",
    "tiger", "lion", "zebra", "horse", "panda",
    "eagle", "shark", "whale", "snake", "wolf",
    "river", "ocean", "mountain", "forest", "desert",
    "island", "valley", "cloud", "storm", "rain",
    "python", "java", "binary", "debug", "server",
    "robot", "sensor", "circuit", "voltage", "signal"
]
placeholders = str()
count = 7
replacements = []
word_list = []
chosen_word = random.choice(words)

figures = [
    [
        "  |  ",
        "     ",
        "     ",
        "     "
    ],
    [
        "  |  ",
        "  O  ",
        "     ",
        "     "
    ],
    [
        "  |  ",
        "  O  ",
        "  |  ",
        "     "
    ],
    [
        "  |  ",
        "  O  ",
        " /|  ",
        "     "
    ],
    [
        "  |  ",
        "  O  ",
        " /|\\ ",
        "     "
    ],
    [
        "  |  ",
        "  O  ",
        " /|\\ ",
        " /   "
    ],
    [
        "  |  ",
        "  O  ",
        " /|\\ ",
        " / \\ "
    ]
]
figures.reverse()
#----------------------------------------------------- Logic Starts --------------------------------------
letter_count = len(chosen_word)
print(f'The word has {letter_count} alphabets.')
fill_in_the_blanks = [""]*letter_count

for places in range(letter_count):
    placeholders += "_"
print(placeholders)

#-----------------------------------------  Check Completion Status ----------------------------------------
def check_completion():
    global status
    if chosen_word == ''.join(placeholders):
        print("You WON! 🏆")
        status = True
    elif '_' in placeholders and count > 0:
        print("Your are close. Go on...")
        status = False
    elif count == 0:
        print("You LOST 😞")
        print(f'The word is {chosen_word}')
        status = True
    else:
        status = False
#-----------------------------------------------------------------------------------------------------------

while not status:
  guess = input("Guess a letter: ").lower()
  if guess in chosen_word and not all(fill_in_the_blanks):
    print(f'{guess}, is correct choice')
    positions = [i for i, char in enumerate(chosen_word) if char == guess]
      
    word_list = list(placeholders)
    for wl in positions:
        word_list[wl] = guess
    placeholders = ''.join(word_list)
    print(placeholders)
    check_completion()
    if status:
        break

  else:
    print(f'{guess} is a wrong choice')
    count -= 1
    for line in figures[count]:
        print(line)
    print(f'You have {count} chances left')
    print(placeholders)
    check_completion()
    if status:
        break
        

