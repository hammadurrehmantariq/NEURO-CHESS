
import chess


def display_position(board):
    print(board)
    print("\nTurn:", "White" if board.turn else "Black")
    print("FEN:", board.fen())


def main():
    board = chess.Board()

    print("Welcome to NeuroChess!")
    display_position(board)

    while not board.is_game_over():
        print("\nLegal moves:")
        print(" ".join(str(move) for move in board.legal_moves))

        move_input = input("\nEnter your move (UCI), or q to quit: ")

        if move_input.lower() == "q":
            break

        try:
            move = chess.Move.from_uci(move_input)

            if move not in board.legal_moves:
                print("Illegal move. Try again.")
                continue

            board.push(move)
            display_position(board)

        except ValueError:
            print("Invalid move format.")

    if board.is_game_over():
        print("\nGame result:", board.result())


if __name__ == "__main__":
    main()
