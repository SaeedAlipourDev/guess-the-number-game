"""Guess the Number - a small command-line game.

The computer picks a random number between 1 and 1000 and the player
tries to guess it, getting a "higher"/"lower" hint after each attempt.
Best results per player are saved to a local high-score file.
"""

import json
import random
from dataclasses import dataclass
from pathlib import Path

LOWER_BOUND = 1
UPPER_BOUND = 1000
SCORES_FILE = Path(__file__).with_name("high_scores.json")

# The game also accepts common Persian yes/no answers, since the
# original author is bilingual: bale/are = yes, na/kheir = no.
YES_ANSWERS = {"YES", "Y", "YE", "YEAH", "BALE", "ARE"}
NO_ANSWERS = {"NO", "N", "NA", "NAH", "KHEIR"}


@dataclass
class GameStats:
    """Tracks the state of a single round."""

    attempts: int = 0
    won: bool = False


def evaluate_guess(target: int, guess: int) -> str:
    """Compare a guess against the target and return the hint to show."""
    if guess < target:
        return "higher"
    if guess > target:
        return "lower"
    return "correct"


def get_valid_guess(lower: int, upper: int) -> int:
    """Ask until the player enters a whole number within [lower, upper]."""
    while True:
        raw = input(f"Enter a number between {lower} and {upper}: ").strip()
        try:
            guess = int(raw)
        except ValueError:
            print("That's not a whole number - try again.")
            continue
        if not lower <= guess <= upper:
            print(f"Please pick a number between {lower} and {upper}.")
            continue
        return guess


def play_round(lower: int = LOWER_BOUND, upper: int = UPPER_BOUND) -> int:
    """Play one round and return the number of attempts it took to win."""
    target = random.randint(lower, upper)
    stats = GameStats()
    print(f"I've picked a number between {lower} and {upper}.")
    while not stats.won:
        guess = get_valid_guess(lower, upper)
        stats.attempts += 1
        hint = evaluate_guess(target, guess)
        if hint == "correct":
            stats.won = True
            tries = "attempt" if stats.attempts == 1 else "attempts"
            print(f"Hell yeah! You found the number in {stats.attempts} {tries}.")
        else:
            print(f"Go {hint}")
    return stats.attempts


def load_scores(path: Path = SCORES_FILE) -> dict:
    """Load the high-score table; fall back to an empty dict on any error."""
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}


def save_scores(scores: dict, path: Path = SCORES_FILE) -> None:
    """Persist the high-score table as JSON."""
    path.write_text(json.dumps(scores, indent=2), encoding="utf-8")


def update_scores(scores: dict, player: str, attempts: int) -> tuple[dict, bool]:
    """Record a result. Returns the updated table and whether it's a new best."""
    best = scores.get(player)
    if best is None or attempts < best:
        scores[player] = attempts
        return scores, True
    return scores, False


def ask_play_again() -> bool:
    """Ask whether to play another round until a clear yes/no is given."""
    while True:
        answer = input("Do you want to play again? (Y / N) ").strip().upper()
        if answer in YES_ANSWERS:
            return True
        if answer in NO_ANSWERS:
            return False
        print("Please answer Y or N.")


def main() -> None:
    print("Welcome to Guess the Number!")
    print("Let's see how lucky and smart you can be :)")
    username = input("Please enter your name to start the game: ").strip()
    print(f"Hello {username}!")
    print()

    scores = load_scores()
    try:
        while True:
            attempts = play_round()
            scores, new_best = update_scores(scores, username, attempts)
            save_scores(scores)
            if new_best:
                tries = "attempt" if attempts == 1 else "attempts"
                print(f"New personal best for {username}: {attempts} {tries}!")
            if not ask_play_again():
                break
    except (KeyboardInterrupt, EOFError):
        # Exit politely on Ctrl+C or Ctrl+D instead of a traceback.
        print()
    print("Thank you for playing! See you.")


if __name__ == "__main__":
    main()
