import random

# Step 1: Create the game boards
def create_board(size):
    return [["~" for _ in range(size)] for _ in range(size)]

# Step 2: Display a board with row and column labels
def display_board(board, hide_ships=False):
    # Print column labels
    print("  ", end="")
    for i in range(len(board[0])):
        print(chr(65 + i), end=" ")
    print()

    # Print rows with their labels
    for idx, row in enumerate(board):
        print(idx, end=" ")  # Row number
        for cell in row:
            if hide_ships and cell == "*":
                print("~", end=" ")
            else:
                print(cell, end=" ")
        print()  # Newline after each row

# Step 3: Parse user input like "A1" into row and column indices
def parse_input(input_str, board_size):
    if len(input_str) < 2 or not input_str[1:].isdigit():
        return None
    column = input_str[0].upper()
    row = input_str[1:]
    if column < 'A' or column >= chr(65 + board_size) or not (0 <= int(row) < board_size):
        return None
    return int(row), ord(column) - 65

# Step 4: Place a ship on a specific board
def place_ship(board, ship_size, ship_positions, ship_name):
    while True:
        orientation = random.choice(["horizontal", "vertical"])
        if orientation == "horizontal":
            row = random.randint(0, len(board) - 1)
            col = random.randint(0, len(board[0]) - ship_size)
            if all(board[row][col + i] == "~" for i in range(ship_size)):
                positions = []
                for i in range(ship_size):
                    board[row][col + i] = "*"
                    positions.append((row, col + i))
                ship_positions.append((ship_name, positions))  # Store ship name with its position
                return
        else:  # vertical
            row = random.randint(0, len(board) - ship_size)
            col = random.randint(0, len(board[0]) - 1)
            if all(board[row + i][col] == "~" for i in range(ship_size)):
                positions = []
                for i in range(ship_size):
                    board[row + i][col] = "*"
                    positions.append((row + i, col))
                ship_positions.append((ship_name, positions))  # Store ship name with its position
                return

# Step 5: Player manually places ships
def player_place_ships(board, ship_sizes, ship_names):
    choice = input("Do you want to place your ships manually (m) or randomly (r)? ").strip().lower()
    if choice == "m":
        print("Place your ships on the board!")
        for i, ship_size in enumerate(ship_sizes):
            while True:
                display_board(board)
                print(f"Placing the {ship_names[i]} (size {ship_size})")
                placement = input("Enter starting position and orientation (h/v) , (e.g., A1h): ").strip().upper()
                if len(placement) < 3:
                    print("Invalid input! Try again.")
                    continue
                position = placement[:-1]
                orientation = placement[-1]
                parsed_position = parse_input(position, len(board))
                if not parsed_position or orientation not in "HV":
                    print("Invalid input! Try again.")
                    continue

                row, col = parsed_position
                if orientation == "H" and col + ship_size <= len(board[0]):
                    # Check availability for horizontal placement
                    valid = True
                    for i in range(ship_size):
                        if board[row][col + i] != "~":
                            valid = False
                            break
                    if valid:
                        for i in range(ship_size):
                            board[row][col + i] = "*"
                        break
                elif orientation == "V" and row + ship_size <= len(board):
                    # Check availability for vertical placement
                    valid = True
                    for i in range(ship_size):
                        if board[row + i][col] != "~":
                            valid = False
                            break
                    if valid:
                        for i in range(ship_size):
                            board[row + i][col] = "*"
                        break
                print("Invalid placement, try again.")
    elif choice == "r":
        print("Randomly placing your ships on the board!")
        ship_positions = []  # Initialize ship positions for the player
        for i, ship_size in enumerate(ship_sizes):
            place_ship(board, ship_size, ship_positions, ship_names[i])
        print("Your ships have been randomly placed.")
        display_board(board)
    
    else:
        print("Invalid choice! Please enter M or R.")
        
    return ship_positions

# Step 6: Check if all ships are sunk
def ships_sunk(board):
    for row in board:
        for cell in row:
            if cell == "*":  # A ship is still present
                return False
    return True

# Step 7: Check if a ship is sunk
def is_ship_sunk(ship_positions, board):
    sunk_ships = []
    for ship_name, ship in ship_positions:
        sunk = True
        for row, col in ship:
            if board[row][col] != "X":  # The ship part is not hit
                sunk = False
                break
        if sunk:
            sunk_ships.append(ship_name)
    return sunk_ships

# Step 8: Take a guess
def take_guess(board, guesses):
    while True:
        row = random.randint(0, len(board) - 1)
        col = random.randint(0, len(board[0]) - 1)
        if [row, col] not in guesses:
            guesses.append([row, col])
            return row, col

# Step 9: Main game loop
def play_battleship():
    # Welcoming message
    print("Welcome to Battleship! Get ready to sink the enemy's ships and protect your own.\n")
    
    board_size = 10
    ship_sizes = [5, 4, 3, 3, 2]
    ship_names = ["Aircraft Carrier", "Battleship", "Submarine", "Destroyer", "Patrol Boat"]

    # Create boards and track ship positions
    player_board = create_board(board_size)
    computer_board = create_board(board_size)
    player_ships = []
    computer_ships = []

    # Place ships
    player_ships = player_place_ships(player_board, ship_sizes, ship_names)
    for i, ship_size in enumerate(ship_sizes):
        place_ship(computer_board, ship_size, computer_ships, ship_names[i])

    player_guesses = []
    computer_guesses = []
    player_score = 0
    computer_score = 0

    player_remaining_ships = len(ship_sizes)  # Initially, all ships are remaining
    computer_remaining_ships = len(ship_sizes)

    print("\nThe game begins! Try to sink each other's ships.")
    while True:
        # Display scores
        print(f"\nYour score: {player_score} | Computer's score: {computer_score}")
        print(f"Ships left: {player_remaining_ships} | Computer's ships left: {computer_remaining_ships}")
        
        # Player's turn
        print("Your turn to guess:")
        display_board(computer_board, hide_ships=True)

        while True:
            guess = input("Enter your guess (e.g., A1): ").strip().upper()
            parsed_guess = parse_input(guess, board_size)
            if not parsed_guess:
                print("Invalid input! Please enter a valid position (e.g., A1).")
                continue
            guess_row, guess_col = parsed_guess
            if [guess_row, guess_col] in player_guesses:
                print("You already guessed that spot! Try again.")
            else:
                player_guesses.append([guess_row, guess_col])
                break

        if computer_board[guess_row][guess_col] == "*":
            print("Hit!")
            computer_board[guess_row][guess_col] = "X"
            player_score += 10

            # Check if a ship is sunk
            sunk_ships = is_ship_sunk(computer_ships, computer_board)
            if sunk_ships:
                print(f"You sunk the following ships: {', '.join(sunk_ships)}")
                player_score += 50
                computer_remaining_ships -= len(sunk_ships)  # Decrease remaining ships

        else:
            print("Miss!")
            computer_board[guess_row][guess_col] = "O"

        # Check if computer is out of ships
        if computer_remaining_ships == 0:
            print("Congratulations! You won!")
            break

        # Computer's turn
        print("\nComputer's turn to guess:")
        display_board(player_board, hide_ships=True)

        guess_row, guess_col = take_guess(player_board, computer_guesses)

        if player_board[guess_row][guess_col] == "*":
            print("Computer hit!")
            player_board[guess_row][guess_col] = "X"
            computer_score += 10

            # Check if a ship is sunk
            sunk_ships = is_ship_sunk(player_ships, player_board)
            if sunk_ships:
                print(f"Computer sunk your ships: {', '.join(sunk_ships)}")
                computer_score += 50
                player_remaining_ships -= len(sunk_ships)  # Decrease remaining ships

        else:
            print("Computer missed!")
            player_board[guess_row][guess_col] = "O"

        # Check if player is out of ships
        if player_remaining_ships == 0:
            print("Game over! The computer won!")
            break