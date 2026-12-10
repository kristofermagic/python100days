# Day 007 — Hangman

- Date: 2026-12-09
- Course lesson: Day 7 — Hangman
- Goal: Build a word-guessing game using functions, lists, loops, and conditions.
- Status: Version 1.0.0 published; improvements planned

## How to play

Guess one letter at a time to reveal a randomly selected programming language.
You win when all letters are revealed and lose after six incorrect guesses.
Repeated guesses do not use another attempt. Uppercase guesses are converted to
lowercase automatically.

## Run

From this project's folder:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

## What I learned

- Use `random.choice()` to select a word from a list.
- Build a list of underscores with `["_"] * len(secret_word)`.
- Use `enumerate()` to find and reveal every occurrence of a guessed letter.
- Store previous guesses in lists to detect repeated guesses.
- Use `while`, `continue`, and `break` to control the game loop.
- Use `" ".join(target_word)` to display the current word.
- Return a dictionary from a function and read its values using keys.

## Separation of concerns

- `print_welcome_message()` displays the banner and attempt limit.
- `get_random_word()` selects the secret word.
- `end_game()` checks the winning and losing rules and returns `won` and `lost`.
- `play()` manages input, updates guesses, and displays the result.

## Checks performed for version 1.0.0

- Winning by revealing every letter, including repeated letters in `java`.
- Losing after six incorrect guesses; the game continues after five.
- Repeating correct and incorrect guesses without using another attempt.
- Accepting uppercase guesses by converting them to lowercase.

## Next steps

1. Validate input before recording a guess: accept one letter, trim surrounding
   spaces, and ask again for empty input, numbers, or multiple characters.
   Currently, these invalid entries count as incorrect guesses.
2. Show the remaining attempts and current word after every new guess,
   including an incorrect guess.
3. Add Hangman ASCII art that changes after each incorrect guess.
4. Offer a replay option after a win or loss.
5. Add automated checks for input validation, repeated guesses, and ending rules.

Version 1.0.0 is saved under the Git tag `v1.0.0`.
