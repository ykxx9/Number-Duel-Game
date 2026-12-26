# Number Duel Game

A terminal-based number duel game written in Python.

## How It Works
- Start each match with a Heads/Tails coin toss.
- The toss winner chooses whether to score (`S`) or defend (`D`) first.
- Each turn, both you and the computer pick a number from `0` to `9`:
  - If the numbers differ, the scorer adds `|you - comp|` to their score.
  - If both pick the same number, the defender stops the innings and roles swap.
- Highest score after both innings wins.

## Tech Stack
- Python 3 (standard library only)

## How to Run
```bash
python game.py
```

## Project History
This game was originally developed locally and later committed to this repository as part of a restoration and documentation effort.
