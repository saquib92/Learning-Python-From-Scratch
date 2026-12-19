def greet():
    # greet the players
    print("Welcome to Tic-Tac-Toe!")
    print("Player 1 is X and Player 2 is O.")
    print("To make a move, enter a number from 1 to 9 corresponding to the board position.")
    print("The positions are numbered as follows:")
    print(" 1 | 2 | 3 ")
    print("---+---+---")
    print(" 4 | 5 | 6 ")
    print("---+---+---")
    print(" 7 | 8 | 9 ")
    


def display_board(board):
    """Print the board using positions 1 through 9 for empty cells."""
    print()
    print(f" {board[0]} | {board[1]} | {board[2]}")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]}")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]}")
    print()


def has_won(board, mark):
    winning_lines = (
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6),
    )
    return any(all(board[index] == mark for index in line) for line in winning_lines)


def get_move(board, player):
    while True:
        choice = input(f"Player {player}, choose a position (1-9): ").strip()
        if not choice.isdigit() or not 1 <= int(choice) <= 9:
            print("Please enter a number from 1 to 9.")
            continue

        index = int(choice) - 1
        if board[index] != str(index + 1):
            print("That position is already taken.")
            continue
        return index


def play_game():
    board = [str(position) for position in range(1, 10)]
    player = "X"

    print("Tic-Tac-Toe")
    display_board(board)

    for turn in range(9):
        index = get_move(board, player)
        board[index] = player
        display_board(board)

        if has_won(board, player):
            print(f"Player {player} wins!")
            return
        if turn == 8:
            print("It's a draw!")
            return
        player = "O" if player == "X" else "X"


def main():
    while True:
        play_game()
        answer = input("Play again? (y/n): ").strip().lower()
        if answer not in {"y", "yes"}:
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
