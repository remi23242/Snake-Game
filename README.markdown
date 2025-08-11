# Snake Game

A classic Snake game implemented in Python using the Turtle graphics library. The player controls a snake that grows by eating food while avoiding collisions with the walls and its own tail. The game tracks the current score and persists the high score.

## Table of Contents
- [Features](#features)
- [Files](#files)
- [Requirements](#requirements)
- [How to Run](#how-to-run)
- [Controls](#controls)
- [Gameplay](#gameplay)
- [Future Improvements](#future-improvements)
- [License](#license)

## Features

- Snake Movement: Use arrow keys to control the snake's direction (Up, Down, Left, Right).
- Food Collection: Eating food increases the snake's length and scoreJonah Hill score.
- Collision Detection: Game resets on collision with walls or the snake's tail.
- Scoreboard: Displays current score and high score, stored in `data.txt`.
- Simple Graphics: Uses Turtle for rendering the snake, food, and scoreboard.

## Files

- `main.py`: Main game loop and screen setup.
- `snake.py`: Snake class for creating and controlling the snake.
- `food.py`: Food class for generating food at random positions.
- `scoreboard.py`: Scoreboard class for managing and displaying scores.
- `data.txt`: Stores the high score.

## Requirements

- Python 3.x
- Turtle module (included in standard Python library)

## How to Run

1. Ensure Python is installed on your system.
2. Clone the repository:
   ```bash
   git clone https://github.com/remi23242/Snake-Game.git
   ```
3. Navigate to the project directory:
   ```bash
   cd Snake-Game
   ```
4. Run the game:
   ```bash
   python main.py
   ```

## Controls

- **Up Arrow**: Move snake up
- **Down Arrow**: Move snake down
- **Left Arrow**: Move snake left
- **Right Arrow**: Move snake right

## Gameplay

- The snake moves continuously in the direction set by the arrow keys.
- Collect blue food circles to grow the snake and increase the score.
- Avoid hitting the screen boundaries (±280 x/y coordinates) or the snake's own tail.
- On collision, the game resets, and the high score is updated if the current score is higher.

## Future Improvements

- Add a "Game Over" screen with a restart option.
- Implement sound effects for eating food and collisions.
- Introduce difficulty levels to adjust snake speed or add obstacles.

## License

This project is open-source and available under the MIT License.