"""SCRUM-8: repeatable checks for the Hangman game."""

import contextlib
import io
import re
import unittest
from unittest.mock import patch

import main as hangman


class HangmanTests(unittest.TestCase):
    def run_game(self, function, answers, words):
        """Supply keyboard answers and words, then collect terminal output."""
        output = io.StringIO()
        with patch("builtins.input", side_effect=answers) as keyboard:
            with patch.object(hangman.random, "choice", side_effect=words) as choose:
                with contextlib.redirect_stdout(output):
                    function()
        self.assertEqual(keyboard.call_count, len(answers))
        self.assertEqual(choose.call_count, len(words))
        return output.getvalue()

    def drawings(self, output):
        """Extract gallows drawings without depending on the welcome banner."""
        return re.findall(r"\n  \+---\+\n.*?=========\n", output, re.DOTALL)

    def test_input_rejects_invalid_answers_and_normalizes_letters(self):
        invalid_answers = ["", "   ", "7", "!", "ja", "j a", "é"]
        for invalid in invalid_answers:
            with self.subTest(invalid=invalid):
                output = io.StringIO()
                with patch("builtins.input", side_effect=[invalid, " J "]) as keyboard:
                    with contextlib.redirect_stdout(output):
                        guess = hangman.get_player_guess()
                self.assertEqual(guess, "j")
                self.assertEqual(keyboard.call_count, 2)
                self.assertIn("Please enter a single letter from a to z.", output.getvalue())

    def test_invalid_guesses_do_not_use_attempts(self):
        output = self.run_game(
            hangman.play, ["", " ", "7", "!", "ja", "é", "j", "a", "v"], ["java"]
        )
        self.assertIn("Congratulations! You've guessed the word: java", output)
        self.assertNotIn("Incorrect guess.", output)
        self.assertEqual(output.count("Remaining attempts: 6"), 4)

    def test_repeated_correct_and_incorrect_guesses_do_not_use_attempts(self):
        output = self.run_game(
            hangman.play, ["j", " J ", "x", " X ", "a", "v"], ["java"]
        )
        self.assertEqual(output.count("You've already guessed that letter."), 2)
        self.assertEqual(output.count("Incorrect guess."), 1)
        self.assertEqual(output.count("Remaining attempts: 5"), 3)
        self.assertIn("Congratulations!", output)

    def test_winning_reveals_all_occurrences_without_using_attempts(self):
        output = self.run_game(hangman.play, ["j", "a", "v"], ["java"])
        self.assertIn("Current word: j a _ a", output)
        self.assertIn("Current word: j a v a", output)
        self.assertEqual(output.count("Remaining attempts: 6"), 4)
        self.assertIn("Congratulations! You've guessed the word: java", output)
        self.assertNotIn("Game over!", output)

    def test_loss_occurs_on_sixth_incorrect_guess(self):
        # No seventh answer is supplied: asking again would fail this test.
        output = self.run_game(hangman.play, ["b", "c", "d", "e", "f", "g"], ["java"])
        remaining = re.findall(r"Remaining attempts: (\d+)", output)
        self.assertEqual(remaining, ["6", "5", "4", "3", "2", "1", "0"])
        self.assertEqual(output.count("Current word: _ _ _ _"), 7)
        self.assertIn("Game over! The word was: java", output)
        self.assertNotIn("Congratulations!", output)

    def test_ending_rules_at_attempt_limit(self):
        self.assertEqual(hangman.end_game(["_"], 5), {"won": False, "lost": False})
        self.assertEqual(hangman.end_game(["_"], 6), {"won": False, "lost": True})
        self.assertEqual(hangman.end_game(["_"], 7), {"won": False, "lost": True})
        self.assertEqual(hangman.end_game(["j", "a"], 5), {"won": True, "lost": False})

    def test_artwork_adds_one_body_part_per_incorrect_guess(self):
        output = self.run_game(hangman.play, ["b", "c", "d", "e", "f", "g"], ["java"])
        drawings = self.drawings(output)
        self.assertEqual(len(drawings), 7)
        self.assertNotIn("O", drawings[0])
        for previous, current in zip(drawings, drawings[1:]):
            self.assertEqual(len(previous), len(current))
            changes = [(a, b) for a, b in zip(previous, current) if a != b]
            self.assertEqual(len(changes), 1)
            self.assertEqual(changes[0][0], " ")
            self.assertIn(changes[0][1], "O|/\\")
        self.assertIn("  O   |\n /|\\  |\n / \\  |", drawings[-1])
        self.assertLess(output.index(drawings[-1]), output.index("Game over!"))

    def test_artwork_does_not_advance_for_correct_invalid_or_repeated_guesses(self):
        output = self.run_game(
            hangman.play, ["", "!", "ja", " J ", "j", "x", " X ", "a", "v"], ["java"]
        )
        drawings = self.drawings(output)
        self.assertEqual(len(drawings), 5)
        self.assertEqual(drawings[0], drawings[1])  # Start and correct j.
        self.assertNotEqual(drawings[1], drawings[2])  # Incorrect x adds the head.
        self.assertEqual(drawings[2], drawings[3])  # Correct a keeps the head.
        self.assertEqual(drawings[3], drawings[4])  # Correct v keeps the head.

    def test_replay_accepts_normalized_answers_and_rejects_other_input(self):
        for answer, expected in [(" Y ", True), (" N ", False)]:
            with self.subTest(answer=answer):
                output = io.StringIO()
                with patch("builtins.input", side_effect=["", "yes", "7", answer]) as keyboard:
                    with contextlib.redirect_stdout(output):
                        result = hangman.ask_play_again()
                self.assertIs(result, expected)
                self.assertEqual(output.getvalue().count("Please enter y or n."), 3)
                self.assertEqual(keyboard.call_count, 4)
                keyboard.assert_called_with("Play again? (y/n) ")

    def test_no_exits_after_a_win_or_loss(self):
        cases = [
            (["j", "a", "v", "n"], "Congratulations!"),
            (["b", "c", "d", "e", "f", "g", "n"], "Game over!"),
        ]
        for answers, ending in cases:
            with self.subTest(ending=ending):
                output = self.run_game(hangman.main, answers, ["java"])
                self.assertIn(ending, output)
                self.assertTrue(output.endswith("Thanks for playing. Goodbye!\n"))

    def test_replay_after_loss_resets_all_round_state(self):
        output = self.run_game(
            hangman.main,
            ["b", "c", "d", "e", "f", "g", " Y ", "r", "u", "b", "y", " N "],
            ["java", "ruby"],
        )
        rounds = output.split("You have 6 incorrect attempts to guess the word.\n")[1:]
        self.assertEqual(len(rounds), 2)
        self.assertIn("Game over! The word was: java", rounds[0])
        self.assertIn("Current word: _ _ _ _\nRemaining attempts: 6", rounds[1])
        self.assertEqual(rounds[1].count("Remaining attempts: 6"), 5)
        self.assertNotIn("You've already guessed", rounds[1])  # b was wrong in round one.
        self.assertIn("Congratulations! You've guessed the word: ruby", rounds[1])
        self.assertEqual(len(set(self.drawings(rounds[1]))), 1)
        self.assertNotIn("O", self.drawings(rounds[1])[0])

    def test_replay_after_win_selects_again_even_if_same_word_is_chosen(self):
        output = self.run_game(
            hangman.main, ["j", "a", "v", "y", "j", "a", "v", "n"], ["java", "java"]
        )
        self.assertEqual(output.count("Congratulations! You've guessed the word: java"), 2)
        self.assertNotIn("You've already guessed", output)
        self.assertEqual(output.count("Remaining attempts: 6"), 8)


if __name__ == "__main__":
    unittest.main()
