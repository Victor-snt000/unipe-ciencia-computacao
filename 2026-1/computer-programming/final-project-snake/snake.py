"""
Snake — Text-Mode Snake
Final Semester Project | Introduction to Programming with Python | Class P1
UNIPÊ — University Center of João Pessoa | Prof. Dr. Leonardo Souto

Topic 09
Members:
    - Aldo Baltar Viana Neto
    - Fábio Nicolas Silva
    - Julio Rafael Quirino Nunes
    - Luiz Ferreira dos Santos Neto
    - Victor Gabriel Alves Guedes dos Santos
Submission date: 08/06/2026

Description:
    The snake is a list of [row, column] positions. On each turn the player
    enters the direction (W, A, S or D) and the snake moves one cell: it gets a
    new head and loses its tail, unless it ate the apple, in which case it grows.
    The game ends when it hits the border, an obstacle or its own body.
    The high score is saved to a file between games.
"""

import os
import random

# ==========================================
# CONSTANTS
# ==========================================
ROWS = 15
COLUMNS = 25
RECORD_FILE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "record.txt"
)

# [row, column] offset of each direction and the opposite direction (no 180° turn)
OFFSETS = {"w": (-1, 0), "s": (1, 0), "a": (0, -1), "d": (0, 1)}
OPPOSITES = {"w": "s", "s": "w", "a": "d", "d": "a"}

INITIAL_SNAKE = [[7, 12], [7, 11], [7, 10]]  # head first
INITIAL_DIRECTION = "d"
OBSTACLES = [[3, 8], [3, 9], [3, 10], [11, 15], [11, 16], [11, 17]]


# ==========================================
# HELPER FUNCTIONS
# ==========================================
def clear_screen():
    """Clears the terminal according to the operating system."""
    os.system("cls" if os.name == "nt" else "clear")


def read_record():
    """Reads the record saved in the file; returns 0 if it does not exist or is invalid."""
    try:
        with open(RECORD_FILE, encoding="utf-8") as file:
            return int(file.read().strip())
    except (FileNotFoundError, ValueError):
        return 0


def save_record(points):
    """Writes the new high score to the file."""
    with open(RECORD_FILE, "w", encoding="utf-8") as file:
        file.write(str(points))


def generate_apple(snake, obstacles):
    """Picks a free position for the apple; returns None if there is none."""
    free = [
        [row, column]
        for row in range(1, ROWS - 1)
        for column in range(1, COLUMNS - 1)
        if [row, column] not in snake and [row, column] not in obstacles
    ]
    return random.choice(free) if free else None


# ==========================================
# RENDERING AND MOVEMENT
# ==========================================
def cell_symbol(position, snake, apple, obstacles):
    """Returns the character that represents what is at a board position."""
    if position == snake[0]:
        return "@"  # head
    if position in snake:
        return "o"  # body
    if position == apple:
        return "A"  # apple
    if position in obstacles:
        return "X"  # obstacle
    return " "


def display_board(snake, apple, obstacles, points, record):
    """Draws the game board in the terminal."""
    clear_screen()
    print(f"RECORD: {record} | POINTS: {points}")
    print("#" * COLUMNS)
    for row in range(1, ROWS - 1):
        cells = "".join(
            cell_symbol([row, column], snake, apple, obstacles)
            for column in range(1, COLUMNS - 1)
        )
        print(f"#{cells}#")
    print("#" * COLUMNS)


def next_head(snake, direction):
    """Calculates the position the head will occupy after moving one cell in the direction."""
    row_delta, column_delta = OFFSETS[direction]
    row, column = snake[0]
    return [row + row_delta, column + column_delta]


def move(snake, direction, ate):
    """Inserts the new head and removes the tail (unless the snake ate)."""
    snake.insert(0, next_head(snake, direction))
    if not ate:
        snake.pop()


def check_collision(snake, obstacles):
    """Checks whether the head hit the walls, obstacles or its own body."""
    row, column = head = snake[0]
    hit_wall = (
        row <= 0 or row >= ROWS - 1 or column <= 0 or column >= COLUMNS - 1
    )
    return hit_wall or head in obstacles or head in snake[1:]


# ==========================================
# MAIN GAME LOOP
# ==========================================
def play():
    """Runs a complete game and updates the record, if it is beaten."""
    record = read_record()
    points = 0
    direction = INITIAL_DIRECTION
    snake = [position[:] for position in INITIAL_SNAKE]
    apple = generate_apple(snake, OBSTACLES)
    final_message = ""

    while not final_message:
        display_board(snake, apple, OBSTACLES, points, record)
        key = input("Direction (W=Up, S=Down, A=Left, D=Right) + ENTER: ")
        key = key.lower().strip()

        # Ignores invalid keys and 180° turns (ENTER keeps the current direction)
        if key in OFFSETS and key != OPPOSITES[direction]:
            direction = key

        ate = next_head(snake, direction) == apple
        move(snake, direction, ate)

        if check_collision(snake, OBSTACLES):
            final_message = "GAME OVER! You crashed."
        elif ate:
            points += 1
            apple = generate_apple(snake, OBSTACLES)
            if apple is None:
                final_message = "VICTORY! You filled the whole board."

    display_board(snake, apple, OBSTACLES, points, record)
    print(f"\n{final_message}")

    if points > record:
        print(f"NEW RECORD! You scored {points} points.")
        save_record(points)
    else:
        print(f"Your final score: {points} points.")


# ==========================================
# MAIN EXECUTION
# ==========================================
def main():
    """Start menu and repeated games."""
    try:
        while True:
            clear_screen()
            print("SNAKE GAME (TERMINAL)")
            input("\nPress ENTER to start the game...")
            play()

            if input("\nPlay again? (y/n): ").lower().strip() != "y":
                break
    except (KeyboardInterrupt, EOFError):
        print()  # clean exit with Ctrl+C / Ctrl+D

    print("\nThanks for playing!")


if __name__ == "__main__":
    main()
