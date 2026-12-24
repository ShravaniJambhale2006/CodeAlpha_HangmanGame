
"""
CodeAlpha Python Programming Internship
Task 1: Hangman Game

A console-based word guessing game.
"""

import random


class HangmanGame:

    WORDS = [
        "python",
        "developer",
        "computer",
        "programming",
        "algorithm"
    ]

    MAX_ATTEMPTS = 6

    def __init__(self):
        self.secret_word = random.choice(self.WORDS)
        self.guessed_letters = set()
        self.incorrect_guesses = 0

    def display_word(self):
        return " ".join(
            letter if letter in self.guessed_letters else "_"
            for letter in self.secret_word
        )

    def is_won(self):
        return all(
            letter in self.guessed_letters
            for letter in self.secret_word
        )

    def is_lost(self):
        return self.incorrect_guesses >= self.MAX_ATTEMPTS

    def guess_letter(self, letter):
        letter = letter.strip().lower()

        if len(letter) != 1 or not letter.isascii() or not letter.isalpha():
            return "Please enter exactly one English letter!"

        if letter in self.guessed_letters:
            return "You have already guessed this letter!"

        self.guessed_letters.add(letter)

        if letter in self.secret_word:
            return "Correct guess!"

        self.incorrect_guesses += 1
        return "Incorrect guess!"

    def display_status(self):
        remaining = self.MAX_ATTEMPTS - self.incorrect_guesses

        print("\n" + "=" * 40)
        print("Word:", self.display_word())
        print("Remaining attempts:", remaining)
        print("Guessed letters:", ", ".join(sorted(self.guessed_letters)) or "None")
        print("=" * 40)

    def play(self):
        print("\nWelcome to HANGMAN GAME!")
        print("Guess the hidden word one letter at a time.")

        while not self.is_won() and not self.is_lost():

            self.display_status()

            try:
                guess = input("\nEnter your guess: ")
            except (EOFError, KeyboardInterrupt):
                print("\nGame interrupted. Thanks for playing!")
                return

            print(self.guess_letter(guess))

        if self.is_won():
            print("\nCongratulations! You won!")
            print("The correct word was:", self.secret_word)
        else:
            print("\nGAME OVER!")
            print("The correct word was:", self.secret_word)


def main():

    print("\n******** HANGMAN GAME ********")

    while True:

        game = HangmanGame()
        game.play()

        try:
            replay = input("\nDo you want to play again? (y/n): ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print("\nThanks for playing!")
            break

        if replay != "y":
            print("\nThank you for playing Hangman!")
            break


if __name__ == "__main__":
    main()
