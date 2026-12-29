
import random

# ASCII Hangman stages
HANGMAN = [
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

# Load words from file
def load_words():
    try:
        with open("words.txt", "r") as file:
            words = [
                word.strip().lower()
                for word in file
               if word.strip().isalpha() and len(word.strip()) >= 3
            ]

        if words:
            return words

    except FileNotFoundError:
        print("Word list not found. Using default words.")

    return ["python", "programming", "computer",
            "internship", "developer", "keyboard"]


# Main Hangman game
def play_game():

    words = load_words()
    secret_word = random.choice(words)

    guessed_letters = set()
    wrong_guesses = 0
    max_attempts = 6

    print("\n================================")
    print("       HANGMAN WORD GAME")
    print("================================")

    while wrong_guesses < max_attempts:

        print(HANGMAN[wrong_guesses])

        # Display hidden word
        display_word = ""

        for letter in secret_word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "

        print("Word:", display_word)
        print("Wrong attempts:", wrong_guesses, "/", max_attempts)
        print("Guessed letters:", " ".join(sorted(guessed_letters)))

        # Check victory
        if all(letter in guessed_letters for letter in secret_word):
            print("\nCongratulations! You guessed the word!")
            print("The word was:", secret_word)
            return

        guess = input("\nEnter a letter: ").lower().strip()

        # Input validation
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter only one alphabetic letter.")
            continue

        # Duplicate prevention
        if guess in guessed_letters:
            print("You already guessed that letter. Try another!")
            continue

        guessed_letters.add(guess)

        if guess in secret_word:
            print("Correct guess!")
        else:
            wrong_guesses += 1
            print("Wrong guess! Try again.")

    # Defeat screen
    print(HANGMAN[6])
    print("\nGAME OVER! You lost.")
    print("The correct word was:", secret_word)


# Start the game
if __name__ == "__main__":
    play_game()
