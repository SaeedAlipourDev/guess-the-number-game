# Guess the Number

A tiny command-line guessing game written in pure Python (no third-party
dependencies). The computer picks a random number between 1 and 1000, and
you try to find it with as few attempts as possible.

## Features

- Input validation - letters and out-of-range numbers get a friendly
  reminder instead of a crash
- Persistent per-player high scores (saved to `high_scores.json`)
- Polite exit on `Ctrl+C` / `Ctrl+D`
- Accepts English *and* Persian yes/no answers (`bale`/`are` = yes,
  `na`/`kheir` = no) - a small bilingual nod from the original author
- Tested with `pytest`

## How to run

Requires Python 3.9+ (only the standard library is used).

```bash
python guess_the_number_game.py
```

## How to play

1. Enter your name.
2. Guess a number between 1 and 1000.
3. After each guess the game tells you to go **higher** or **lower**.
4. Find the number in as few attempts as you can - your best score is
   remembered per player.

## Running the tests

```bash
pip install pytest
pytest
```

## Project structure

```
guess-the-number/
├── guess_the_number_game.py   # the game
├── tests/
│   └── test_guess_the_number_game.py
├── .gitignore
├── LICENSE
└── README.md
```

## License

MIT - see [LICENSE](LICENSE).
