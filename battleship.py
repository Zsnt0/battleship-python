"""
Battleship (EE202, Fall 2024) - fixed version.

Changes from the original battleship.py:
  1. The game now starts: play_battleship() is called at the bottom of the file.
  2. Manual placement no longer crashes: ship_positions is created for every path,
     and manually placed ships are recorded with their names, so the computer
     can sink them and the remaining-ships counter works.
  3. An invalid choice (not M or R) asks again instead of crashing.
  4. The computer uses a simple hunt/target strategy: after a hit it tries the
     neighbouring cells before going back to random guesses.
"""

import random


def create_board(size):
    return [["~" for _ in range(size)] for _ in range(size)]


def display_board(board, hide_ships=False):
    print("  ", end="")
    for i in range(len(board[0])):
        print(chr(65 + i), end=" ")
    print()
    for idx, row in enumerate(board):
        print(idx, end=" ")
        for cell in row:
            if hide_ships and cell == "*":
                print("~", end=" ")
            else:
                print(cell, end=" ")
        print()


def parse_input(input_str, board_size):
    if len(input_str) < 2 or not input_str[1:].isdigit():
        return None
    column = input_str[0].upper()
    row = input_str[1:]
    if column < "A" or column >= chr(65 + board_size) or not (0 <= int(row) < board_size):
        return None
    return int(row), ord(column) - 65


def cells_for(row, col, ship_size, horizontal):
    if horizontal:
        return [(row, col + i) for i in range(ship_size)]
    return [(row + i, col) for i in range(ship_size)]


def fits(board, cells):
    size = len(board)
    return all(0 <= r < size and 0 <= c < size and board[r][c] == "~" for r, c in cells)


def mark_ship(board, cells, ship_positions, ship_name):
    for r, c in cells:
        board[r][c] = "*"
    ship_positions.append((ship_name, cells))


def place_ship(board, ship_size, ship_positions, ship_name):
    while True:
        horizontal = random.choice([True, False])
        row = random.randint(0, len(board) - 1)
        col = random.randint(0, len(board[0]) - 1)
        cells = cells_for(row, col, ship_size, horizontal)
        if fits(board, cells):
            mark_ship(board, cells, ship_positions, ship_name)
            return


def player_place_ships(board, ship_sizes, ship_names):
    ship_positions = []
    while True:
        choice = input("Do you want to place your ships manually (m) or randomly (r)? ").strip().lower()
        if choice in ("m", "r"):
            break
        print("Invalid choice! Please enter M or R.")

    if choice == "r":
        for ship_size, ship_name in zip(ship_sizes, ship_names):
            place_ship(board, ship_size, ship_positions, ship_name)
        print("Your ships have been randomly placed.")
        display_board(board)
        return ship_positions

    print("Place your ships on the board!")
    for ship_size, ship_name in zip(ship_sizes, ship_names):
        while True:
            display_board(board)
            print(f"Placing the {ship_name} (size {ship_size})")
            placement = input("Enter starting position and orientation (h/v), e.g. A1h: ").strip().upper()
            if len(placement) < 3 or placement[-1] not in "HV":
                print("Invalid input! Try again.")
                continue
            parsed = parse_input(placement[:-1], len(board))
            if not parsed:
                print("Invalid input! Try again.")
                continue
            row, col = parsed
            cells = cells_for(row, col, ship_size, placement[-1] == "H")
            if fits(board, cells):
                mark_ship(board, cells, ship_positions, ship_name)
                break
            print("Invalid placement, try again.")
    return ship_positions


def newly_sunk(ship_positions, board, already_sunk):
    sunk = []
    for ship_name, cells in ship_positions:
        if ship_name not in already_sunk and all(board[r][c] == "X" for r, c in cells):
            sunk.append(ship_name)
            already_sunk.add(ship_name)
    return sunk


def computer_guess(board, guesses, targets):
    size = len(board)
    while targets:
        r, c = targets.pop()
        if 0 <= r < size and 0 <= c < size and (r, c) not in guesses:
            guesses.add((r, c))
            return r, c
    while True:
        r = random.randint(0, size - 1)
        c = random.randint(0, size - 1)
        if (r, c) not in guesses:
            guesses.add((r, c))
            return r, c


def play_battleship():
    print("Welcome to Battleship! Get ready to sink the enemy's ships and protect your own.\n")

    board_size = 10
    ship_sizes = [5, 4, 3, 3, 2]
    ship_names = ["Aircraft Carrier", "Battleship", "Submarine", "Destroyer", "Patrol Boat"]

    player_board = create_board(board_size)
    computer_board = create_board(board_size)

    player_ships = player_place_ships(player_board, ship_sizes, ship_names)
    computer_ships = []
    for ship_size, ship_name in zip(ship_sizes, ship_names):
        place_ship(computer_board, ship_size, computer_ships, ship_name)

    player_guesses = set()
    computer_guesses = set()
    computer_targets = []
    player_sunk, computer_sunk = set(), set()
    player_score = computer_score = 0

    print("\nThe game begins! Try to sink each other's ships.")
    while True:
        print(f"\nYour score: {player_score} | Computer's score: {computer_score}")
        print(f"Your ships left: {len(ship_sizes) - len(computer_sunk)} | "
              f"Computer's ships left: {len(ship_sizes) - len(player_sunk)}")

        print("Your turn to guess:")
        display_board(computer_board, hide_ships=True)
        while True:
            parsed = parse_input(input("Enter your guess (e.g., A1): ").strip().upper(), board_size)
            if not parsed:
                print("Invalid input! Please enter a valid position (e.g., A1).")
            elif parsed in player_guesses:
                print("You already guessed that spot! Try again.")
            else:
                player_guesses.add(parsed)
                break
        r, c = parsed
        if computer_board[r][c] == "*":
            print("Hit!")
            computer_board[r][c] = "X"
            player_score += 10
            sunk = newly_sunk(computer_ships, computer_board, player_sunk)
            if sunk:
                print(f"You sunk: {', '.join(sunk)}")
                player_score += 50 * len(sunk)
        else:
            print("Miss!")
            computer_board[r][c] = "O"
        if len(player_sunk) == len(ship_sizes):
            print("Congratulations! You won!")
            break

        print("\nComputer's turn:")
        r, c = computer_guess(player_board, computer_guesses, computer_targets)
        print(f"Computer guesses {chr(65 + c)}{r}")
        if player_board[r][c] == "*":
            print("Computer hit!")
            player_board[r][c] = "X"
            computer_score += 10
            computer_targets.extend([(r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)])
            sunk = newly_sunk(player_ships, player_board, computer_sunk)
            if sunk:
                print(f"Computer sunk your: {', '.join(sunk)}")
                computer_score += 50 * len(sunk)
        else:
            print("Computer missed!")
            player_board[r][c] = "O"
        display_board(player_board)
        if len(computer_sunk) == len(ship_sizes):
            print("Game over! The computer won!")
            break


if __name__ == "__main__":
    play_battleship()
