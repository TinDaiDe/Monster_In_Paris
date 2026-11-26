import random
HANGMAN_PICS = [
  """
  +---+
  |   |
      |
      |
      |
      |
=========""",
  """
  +---+
  |   |
  O   |
      |
      |
      |
=========""",
  """
  +---+
  |   |
  O   |
  |   |
      |
      |
=========""",
  """
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========""",
  """
  +---+
  |   |
  O   |
 /|\\ |
      |
      |
=========""",
  """
  +---+
  |   |
  O   |
 /|\\  |
 /    |
      |
=========""",
  """
  +---+
  |   |
  O   |
 /|\\ |
 / \\ |
      |
========="""
]

words = [
    "HELLO",
    "HANGMAN",
    "school"]
word = random.choice(words)
Char_wrong = []
Correct_char = []
MAX_WRONG = 6
win_flag = False

def display_word():
    display = []
    for ch in word.upper():
        if ch in Correct_char:
            display.append(ch)
        else:
            display.append("_")
    return "".join(display)

while len(Char_wrong) < MAX_WRONG:
    if all(ch in Correct_char for ch in word.upper()):
        print("Chúc Mừng bạn đã chiến thắng")
        win_flag = True
        break
    char_guess = input("Hay nhap 1 chu cai vao de tim tu bi an ").strip().upper()
    if char_guess in Correct_char:
        print("\n Ban da nhap tu nay roi \n")
        continue
    elif char_guess in word:
        Correct_char.append(char_guess)
        Massage = "Ban da nhap dung"
    else:
        Char_wrong.append(char_guess)
        Massage = "Ban da nhap sai"
    
    print(HANGMAN_PICS[len(Char_wrong)])
    print(Massage)
    print(display_word())
    print("correct word: ", Correct_char)
if not win_flag:
    print("Ban da thua")
    print (word)