# Day 007 — Hangman

- Date: 2026-12-09
- Course lesson: Day 7 — Hangman
- Goal: Build a word-guessing game using functions, lists, loops, and conditions.
- Status: Complete — game features implemented and all 12 automated tests passed

## How to play

Guess one letter at a time to reveal a randomly selected programming language.
You win when all letters are revealed and lose after six incorrect guesses.
Repeated guesses do not use another attempt. Uppercase guesses are converted to
lowercase automatically.
Surrounding spaces are removed. Enter one letter from `a` to `z`; empty input,
numbers, symbols, and multiple characters are rejected without using an attempt.
After each valid, new guess, the game shows the current word and remaining
incorrect attempts. Only a new incorrect letter reduces the remaining attempts.
An empty gallows appears at the start. Each new incorrect guess adds one body
part; the sixth completes the drawing. Correct, invalid, and repeated guesses
do not advance it.
After a win or loss, enter `y` at `Play again? (y/n)` for a fresh round, or `n`
to exit. Uppercase answers and surrounding spaces are accepted; other answers
prompt again. Each round randomly selects a word, which may be the same as the
previous round, and resets guesses, attempts, and artwork.

## Run

From this project's folder:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

## Run automated tests — SCRUM-8

From this project's folder, with its virtual environment activated:

```sh
python -m unittest discover -s . -p 'test_*.py' -v
```

Without a virtual environment, use `python3` instead of `python`. Tests use only
Python's standard library, so no additional packages are needed.

`test_main.py` contains 12 tests covering input validation, uppercase and spaces,
attempt counts, repeated guesses, wins, losses, artwork, and replay. Tests supply
keyboard answers with `unittest.mock.patch` and control `random.choice()` so each
scenario produces consistent results without manual input. Terminal output is
captured with `io.StringIO` for checking messages, drawings, and remaining attempts.

## What I learned

- Use `random.choice()` to select a word from a list.
- Build a list of underscores with `["_"] * len(secret_word)`.
- Use `enumerate()` to find and reveal every occurrence of a guessed letter.
- Store previous guesses in lists to detect repeated guesses.
- Use `while`, `continue`, and `break` to control the game loop.
- Use `" ".join(target_word)` to display the current word.
- Return a dictionary from a function and read its values using keys.
- Use raw multiline strings (`r"""..."""`) to preserve backslashes in ASCII art.
- Write `unittest.TestCase` methods and assertions to check expected behavior.
- Temporarily replace keyboard input and random choices with `patch()` in tests.

## Separation of concerns

- `print_welcome_message()` displays the banner and attempt limit.
- `get_random_word()` selects the secret word.
- `end_game()` checks the winning and losing rules and returns `won` and `lost`.
- `get_player_guess()` normalizes input and asks again until it is one letter from `a` to `z`.
- `print_hangman()` selects the drawing using the number of incorrect guesses.
- `print_game_status()` displays the drawing, current word, and remaining attempts.
- `play()` manages input, updates guesses, and displays the result.
- `ask_play_again()` accepts a yes/no choice and returns a boolean.
- `main()` runs rounds until the player chooses to stop, then says goodbye.

## Checks performed for version 1.0.0

- Winning by revealing every letter, including repeated letters in `java`.
- Losing after six incorrect guesses; the game continues after five.
- Repeating correct and incorrect guesses without using another attempt.
- Accepting uppercase guesses by converting them to lowercase.

## Next steps

### Version 2 work — SCRUM-4

Implemented player input validation. Checked empty input, spaces, numbers,
symbols, multiple characters, and letters outside `a` to `z`. These are rejected
without recording a guess or using an attempt. Also verified uppercase and
surrounding spaces, repeated guesses after normalization, winning, and losing
after six incorrect letters.

### Version 2 work — SCRUM-5

Implemented current-word and remaining-attempt feedback after each valid, new
guess. Checked correct and incorrect letters, invalid input, repeated guesses,
and the final winning and losing turns. Only new incorrect letters reduce
attempts; a losing turn displays zero attempts remaining.

### Version 2 work — Hangman artwork

Added seven ASCII drawings: empty gallows followed by six body parts. Checked
that each incorrect guess adds exactly one part and the final drawing appears
before the loss message. Also checked that correct, invalid, and repeated
guesses do not advance the artwork, and the word and attempts remain visible.

### Version 2 work — Replay

Added a replay prompt after wins and losses. Checked `y` and `n`, uppercase and
surrounding spaces, repeated prompts for invalid answers, and the goodbye message.
Also played multiple rounds with controlled word choices to verify that guesses,
revealed letters, attempts, and artwork reset, and each round selects a word again.

### Version 2 work — SCRUM-8

Added and ran 12 automated tests successfully. They verify invalid and repeated
guesses preserve attempts, all occurrences of a correct letter are revealed,
the sixth mistake ends the game, artwork advances only on new incorrect guesses,
and replay resets round state. Replay tests cover wins, losses, invalid yes/no
answers, normalization, and exiting with a goodbye message.

### Next steps

The project is complete. All planned improvements and automated tests are implemented.
Optionally publish a `v2.0.0` tag for the finished game; the existing release tag
remains `v1.0.0`.

Version 1.0.0 is saved under the Git tag `v1.0.0`.
