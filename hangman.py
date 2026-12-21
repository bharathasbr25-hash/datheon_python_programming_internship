
import random

WORDS = ["python", "computer", "programming", "keyboard", "internet"]

GALLOWS = [
    """
  +---+
  |   |
      |
      |
      |
      |
=========
""",
    """
  +---+
  |   |
  O   |
      |
      |
      |
=========
""",
    """
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
""",
    """
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========
""",
    """
  +---+
  |   |
  O   |
 /|\\  |
      |
      |
=========
""",
    """
  +---+
  |   |
  O   |
 /|\\  |
 /    |
      |
=========
""",
    """
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
      |
=========
"""
]

MAX_ATTEMPTS = 6


def show_word(secret_word, correct_letters):
    return " ".join(
        letter if letter in correct_letters else "_"
        for letter in secret_word
    )


def get_guess():
    while True:
        guess = input("Enter one letter: ").lower().strip()

        if len(guess) == 1 and guess.isalpha():
            return guess

        print("Please enter only one alphabet letter.")


def play_game():
    secret_word = random.choice(WORDS)
    correct_letters = set()
    guessed_letters = set()
    wrong_attempts = 0

    print("Welcome to Hangman!")

    while wrong_attempts < MAX_ATTEMPTS:
        print(GALLOWS[wrong_attempts])
        print("Word:", show_word(secret_word, correct_letters))
        print("Guessed letters:", ", ".join(sorted(guessed_letters)) or "None")
        print("Attempts remaining:", MAX_ATTEMPTS - wrong_attempts)

        if all(letter in correct_letters for letter in secret_word):
            print("\nCongratulations! You won!")
            return

        guess = get_guess()

        if guess in guessed_letters:
            print("You already guessed that letter. No attempt was deducted.")
            continue

        guessed_letters.add(guess)

        if guess in secret_word:
            correct_letters.add(guess)
            print("Correct guess!")
        else:
            wrong_attempts += 1
            print("Wrong guess!")

    print(GALLOWS[MAX_ATTEMPTS])
    print(f"Game over! The word was: {secret_word}")


if __name__ == "__main__":
    play_game()
