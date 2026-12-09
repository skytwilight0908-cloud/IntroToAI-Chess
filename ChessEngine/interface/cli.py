
import chess
from game.chess_game import ChessGame

class ChessCLI:
    def __init__(self):
        self.game = ChessGame()

    def display(self):
        print("\n")
        self.game.display_board()
        print("\n")

    def get_player_move(self):
        # Receive a move from the player using SAN notation. Example: e4, Nf3, O-O
        while True:
            user_input = input("Your move: ").strip()
            try:
                move = self.game.get_board().parse_san(user_input)
                if self.game.make_move(move): return
            except ValueError:
                print("Invalid move. Please try again.")

    def display_game_result(self):
        result = self.game.get_game_result()
        print("\nGame Over!")

        if result == "1-0": print("White wins!")
        elif result == "0-1": print("Black wins!")
        else: print("Draw!")

    def play(self):
        print("Welcome to Chess Engine!")
        print("You are playing as White.")

        while not self.game.is_game_over():
            self.display()

            if self.game.get_board().turn == chess.WHITE: self.get_player_move()
            else:
                print("Black's turn.")

                # AI will be implemented later.
                # For now, wait for a human move.
                self.get_player_move()

        self.display()
        self.display_game_result()
