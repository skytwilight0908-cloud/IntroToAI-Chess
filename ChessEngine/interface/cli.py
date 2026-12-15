import chess
from game.chess_game import ChessGame
from engine.chess_engine import ChessEngine

class ChessCLI:
    def __init__(self):
        self.game = ChessGame()
        self.engine = None
        self.quit_requested = False
        self.resigned = False
    # ---------------- Configuration ----------------
    def setup_game(self):
        print("\n========== CHESS ENGINE ==========")
        print("1. Minimax")
        print("2. Alpha-Beta")
        
        while True:
            choice = input("Select algorithm [2]: ").strip() or "2"
            
            if choice == "1":
                algorithm = "minimax"
                break
            elif choice == "2":
                algorithm = "alphabeta"
                break
            
            print("Invalid choice. Please select 1 or 2.")

        while True:
            try:
                depth_input = input("Search depth [3]: ").strip()
                depth = int(depth_input) if depth_input else 3
                if depth < 1:
                    raise ValueError
                break
            except ValueError:
                print("Please enter a positive integer.")
        
        self.engine = ChessEngine(
            depth=depth,
            algorithm=algorithm
        )
        print("\nGame configuration:")
        print(f"Algorithm    : {self.engine.algorithm}")
        print(f"Search Depth : {self.engine.depth}")
        print("Player       : White")
        print("AI           : Black")
    # ---------------- Display ----------------
    def display_board(self):
        print("\n" + self.game.get_board().unicode())
    def display_status(self):
        board = self.game.get_board()
        if board.turn == chess.WHITE:
            print("\nYour turn (White).")
        else:
            print("\nAI is thinking...")
    def display_help(self):
        print("\n========== COMMANDS ==========")
        print("Enter a move : e4, Nf3, O-O, ...")
        print("board        : Display the chessboard")
        print("moves        : Display move history")
        print("undo         : Undo the last turn")
        print("help         : Display available commands")
        print("resign       : Resign the game")
        print("quit         : Exit the game")
    
    def display_moves(self):
        board = self.game.get_board()
        temp_board = board.root()
        moves = []
        move_stack = list(board.move_stack)
        for move in move_stack:
            san = temp_board.san(move)
            if temp_board.turn == chess.WHITE:
                moves.append(f"{temp_board.fullmove_number}. {san}")
            else:
                moves[-1] += f" {san}"
            temp_board.push(move)
        print("\nMove History:")
        
        if not moves:
            print("No moves have been played.")
        else:
            print(" | ".join(moves))
    # ---------------- Player ----------------
    def get_player_move(self):
        board = self.game.get_board()
        while True:
            user_input = input("\nYour move: ").strip()
            if not user_input:
                continue
            command = user_input.lower()
            if command == "board":
                self.display_board()
                continue
            elif command == "moves":
                self.display_moves()
                continue
            elif command == "help":
                self.display_help()
                continue
            elif command == "undo":
                self.undo_move()
                return True
            elif command == "resign":
                self.resigned = True
                return False
            elif command == "quit":
                self.quit_requested = True
                return False
            try:
                move = board.parse_san(user_input)
                san = board.san(move)
                if self.game.make_move(move):
                    print(f"You played: {san}")
                    self.display_board()
                    return True
            except ValueError:
                print("Invalid move. Please try again.")
    # ---------------- AI ----------------
    def make_ai_move(self):
        board = self.game.get_board()
        best_move, best_score = self.engine.search(board)
        if best_move is None:
            return
        
        san = board.san(best_move)
        self.game.make_move(best_move)
        stats = self.engine.get_search_statistics()
        print("\n========== AI MOVE ==========")
        print(f"Move         : {san}")
        print(f"Algorithm    : {self.engine.algorithm}")
        print(f"Search Depth : {self.engine.depth}")
        print(f"Nodes        : {stats['nodes']}")
        
        if stats["cutoffs"] is not None:
            print(f"Cutoffs      : {stats['cutoffs']}")
        else:
            print("Cutoffs      : N/A")
        print(f"Thinking Time: {stats['elapsed_time']:.3f} seconds")
        print("=============================")
        self.display_board()
    # ---------------- Game Management ----------------
    def undo_move(self):
        board = self.game.get_board()
        if not board.move_stack:
            print("No moves to undo.")
            return
        
        # Undo the AI move and the player's previous move.
        # This returns the game to the player's turn.
        undo_count = min(2, len(board.move_stack))
        for _ in range(undo_count):
            self.game.undo_move()
        
        print(f"\nUndid {undo_count} move(s).")
        self.display_board()
    
    def display_game_result(self):
        result = self.game.get_game_result()
        print("\n========== GAME OVER ==========")
        if self.resigned:
            print("You resigned. Black wins!")
        elif result == "1-0":
            print("White wins!")
        elif result == "0-1":
            print("Black wins!")
        else:
            print("The game is a draw.")
        print("===============================")
    # ---------------- Main Loop ----------------
    def play(self):
        self.setup_game()
        self.display_help()
        self.display_board()
        
        while not self.game.is_game_over():
            if self.quit_requested or self.resigned:
                break
            self.display_status()
            
            if self.game.get_board().turn == chess.WHITE:
                if not self.get_player_move():
                    break
            
            else:
                self.make_ai_move()
        
        if self.resigned or self.game.is_game_over():
            self.display_game_result()
        if self.quit_requested:
            print("\nGame terminated.")


if __name__ == "__main__":
    try:
        ChessCLI().play()
    except KeyboardInterrupt:
        print("\n\nGame interrupted.")
