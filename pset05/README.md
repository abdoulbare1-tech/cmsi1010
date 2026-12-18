
# Flyer
## About the Game
Flyer is a simple bird-themed arcade game built with Python and Pygame. The player controls a bird and tries to avoid green pipes for as long as possible.

## How to Play
- Press the UP arrow to move the bird up.
- Press the DOWN arrow to move the bird down.
- Avoid hitting the pipes.
- Earn one point for every pipe passed.
- When the game ends, your final score and a random quote will appear.

## Controls
- UP Arrow: Move up
- DOWN Arrow: Move down
- R: Restart the game
- ESC: Quit the game

## Features
- Keyboard-controlled bird movement
- Moving pipes with random gaps
- Collision detection
- Score tracking
- Random quotes from the QuotesHub API
- Automatic score history saved in scores.txt

## Requirements
- Python 3
- Pygame
- Requests

## Installation

Install the required packages:

```bash
pip install -r requirements.txt
```

## Run the Game

```bash
python main.py
```

## Score History
Every completed game saves the date, time, and final score in scores.txt.
