"""Daily Python course project."""
import random

constants = { "max_attempts": 6 }

def print_welcome_message():    
    print("""
                                                                                          
88        88                                    88b           d88                         
88        88                                    888b         d888                         
88        88                                    88`8b       d8'88                         
88aaaaaaaa88 ,adPPYYba, 8b,dPPYba,   ,adPPYb,d8 88 `8b     d8' 88 ,adPPYYba, 8b,dPPYba,   
88""""""""88 ""     `Y8 88P'   `"8a a8"    `Y88 88  `8b   d8'  88 ""     `Y8 88P'   `"8a  
88        88 ,adPPPPP88 88       88 8b       88 88   `8b d8'   88 ,adPPPPP88 88       88  
88        88 88,    ,88 88       88 "8a,   ,d88 88    `888'    88 88,    ,88 88       88  
88        88 `"8bbdP"Y8 88       88  `"YbbdP"Y8 88     `8'     88 `"8bbdP"Y8 88       88  
                                     aa,    ,88                                           
                                      "Y8bbdP"                                            

""")
    print("\n")
    print(f"You have {constants['max_attempts']} incorrect attempts to guess the word.")

def get_random_word() -> str:
    words = ["python", "java", "javascript", "ruby", "swift"]
    return random.choice(words)

def end_game(target_word, incorrect_attempts) -> dict:
    """Check the winning and losing rules without changing the game."""
    return {
        "won": "_" not in target_word,
        "lost": incorrect_attempts >= constants["max_attempts"],
    }

def get_player_guess() -> str:
    """Ask again until the player enters one letter from a to z."""
    while True:
        guess = input("Enter a letter: ").strip().lower()
        if len(guess) == 1 and guess in "abcdefghijklmnopqrstuvwxyz":
            return guess
        print("Please enter a single letter from a to z.")

def print_hangman(incorrect_attempts):
    """Display one of seven drawings, from empty gallows to six body parts."""
    stages = [
        r"""
  +---+
  |   |
      |
      |
      |
      |
=========""",
        r"""
  +---+
  |   |
  O   |
      |
      |
      |
=========""",
        r"""
  +---+
  |   |
  O   |
  |   |
      |
      |
=========""",
        r"""
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========""",
        r"""
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========""",
        r"""
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========""",
        r"""
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========""",
    ]
    print(stages[incorrect_attempts])

def print_game_status(target_word, incorrect_attempts):
    """Display the drawing, revealed letters, and remaining attempts."""
    print_hangman(incorrect_attempts)
    print("Current word: " + " ".join(target_word))
    remaining_attempts = constants["max_attempts"] - incorrect_attempts
    print(f"Remaining attempts: {remaining_attempts}")

def play():
    """Play Hangman until the word is guessed or six incorrect guesses are made."""


    print_welcome_message()
    secret_word = get_random_word()
    target_word = ["_"] * len(secret_word)
    guessed_letters = []
    incorrect_letters = []

    print_game_status(target_word, len(incorrect_letters))

    while True:
        status = end_game(target_word, len(incorrect_letters))
        if status["won"] or status["lost"]:
            break

        guess = get_player_guess()
        if guess in guessed_letters:
            print("You've already guessed that letter.")
            continue

        guessed_letters.append(guess)
        if guess in secret_word:
            for index, letter in enumerate(secret_word):
                if letter == guess:
                    target_word[index] = guess
            print(f"Correct guess! The letter '{guess}' is in the word.")
        else:
            incorrect_letters.append(guess)
            print(f"Incorrect guess. Try again. --> {' '.join(incorrect_letters)}")

        print_game_status(target_word, len(incorrect_letters))

    if status["won"]:
        print("Congratulations! You've guessed the word: " + secret_word)
    else:
        print("Game over! The word was: " + secret_word)
    

    

def ask_play_again() -> bool:
    """Ask until the player chooses to start another round or exit."""
    while True:
        answer = input("Play again? (y/n) ").strip().lower()
        if answer == "y":
            return True
        if answer == "n":
            return False
        print("Please enter y or n.")

def main():
    """Run fresh rounds until the player chooses to stop."""
    print("Ready for today's Python project!")
    while True:
        play()
        if not ask_play_again():
            print("Thanks for playing. Goodbye!")
            break

if __name__ == "__main__":
    main()
