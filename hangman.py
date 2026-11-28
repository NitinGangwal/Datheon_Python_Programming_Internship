#Python Programming Internship-Datheon
#task-1 "Hangman.py"
import random

# 6 galat attempts ke liye ASCII Art stages
HANGMAN_PICS = [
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

# Secret words ki list
WORDS = [
    "PYTHON", "DATHEON", "INTERNSHIP", "DEVELOPER", "KEYBOARD",
    "ALGORITHM", "FUNCTION", "VARIABLE", "TERMINAL", "PROGRAMMING"
]

def play_hangman():
    secret_word = random.choice(WORDS)
    guessed_letters = set()
    wrong_guesses = 0
    max_attempts = 6

    print("=========================================")
    print("   WELCOME TO TERMINAL HANGMAN GAME!     ")
    print("=========================================")

    while wrong_guesses < max_attempts:
        # Current Hangman stage dikhana
        print(HANGMAN_PICS[wrong_guesses])
        
        # Masked word dikhana (jaise: _ A _ H E O N)
        display_word = [letter if letter in guessed_letters else "_" for letter in secret_word]
        print("Word:", " ".join(display_word))
        print(f"Remaining Attempts: {max_attempts - wrong_guesses}")
        print("Guessed Letters:", ", ".join(sorted(guessed_letters)) if guessed_letters else "None")

        # Check karna ki user jeet gaya ya nahi
        if "_" not in display_word:
            print("\n🎉 CONGRATULATIONS! You guessed the word:", secret_word)
            break

        # User se input lena
        guess = input("\nGuess a letter: ").strip().upper()

        # Input validation (sirf 1 alphabet hona chahiye)
        if len(guess) != 1 or not guess.isalpha():
            print("⚠️ Please enter a single valid alphabet letter.")
            continue

        # Duplicate guess check (bina penalty ke)
        if guess in guessed_letters:
            print(f"⚠️ You already guessed '{guess}'. Try a different letter!")
            continue

        guessed_letters.add(guess)

        # Check karna ki letter word mein hai ya nahi
        if guess in secret_word:
            print(f"✅ Good job! '{guess}' is in the word.")
        else:
            wrong_guesses += 1
            print(f"❌ Wrong guess! '{guess}' is not in the word.")

    # Agar 6 attempts khatam ho gaye
    if wrong_guesses == max_attempts:
        print(HANGMAN_PICS[wrong_guesses])
        print("\n💀 GAME OVER! You ran out of attempts.")
        print("The secret word was:", secret_word)

if __name__ == "__main__":
    play_hangman()


