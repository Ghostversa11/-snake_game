🐍 Snake Game (Python + Pygame)

A clean, retro-neon Snake game built with Python and Pygame. Guide the snake around the grid, eat food to grow longer, and try to beat your high score — without hitting the walls or yourself!

## Preview

```
┌──────────────────────────────┐
│ SCORE 00050   BEST 00080     │
├──────────────────────────────┤
│                              │
│     ███                      │
│       ██                  ●  │
│        ██                    │
│                              │
└──────────────────────────────┘
```

## About the Game

Snake is one of the most classic arcade games ever made. You control a growing snake that moves around a grid. Every time the snake eats a piece of food, it gets longer and your score goes up by 10 points. The challenge? Don't run into the walls or your own tail — because the longer you get, the harder it becomes!

This version features a modern retro-neon look with smooth movement, a pulsing food animation, and a score tracker so you can always try to beat your personal best.

## How It Works

The snake is represented as a list of grid positions. On every game tick, a new head is added in the direction the player is moving. If the snake eats food, the tail stays (making it grow longer); otherwise the tail is removed, keeping the length the same. The game ends when the head goes out of bounds or overlaps any part of the snake's own body.

## Features

- Smooth grid-based movement
- Pulsing food animation
- HUD with live score + best score tracking
- Game-over screen with restart
- WASD and Arrow key support

## Requirements

- Python 3.7+
- pygame

## Installation

```bash
pip install pygame
python snake_game.py
```

## Controls

| Key | Action |
|-----|--------|
| `W` / `↑` | Move Up |
| `S` / `↓` | Move Down |
| `A` / `←` | Move Left |
| `D` / `→` | Move Right |
| `SPACE` | Restart (after game over) |

## Tips

- Plan ahead — the snake moves continuously and you can't stop it, so think a few moves ahead.
- Stay near the edges early on to leave more open space in the middle as the snake grows.
- Each piece of food is worth 10 points. See how high you can go!

## License

MIT
