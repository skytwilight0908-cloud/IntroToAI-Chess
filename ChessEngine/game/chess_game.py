import chess

class ChessGame:
    def __init__(self):
        # Initialize a new chess game.
        self.board = chess.Board()
    
    def get_board(self):
        # Return the current board state.
        return self.board
    
    def get_legal_moves(self):
        # Return all legal moves in the current position.
        return list(self.board.legal_moves)
    
    def make_move(self, move):
        # Execute a move if it is legal. True if the move is successful, false otherwise
        if move not in self.board.legal_moves: return False
        self.board.push(move)
        return True
    
    def undo_move(self):
        # Undo the last move. True if successful, False if there is no previous move.
        if len(self.board.move_stack) == 0: return False
        self.board.pop()
        return True
    
    def is_check(self):
        # Check whether the current player is in check.
        return self.board.is_check()
    
    def is_checkmate(self):
        # Check whether the current position is checkmate.
        return self.board.is_checkmate()
    
    def is_stalemate(self):
        # Check whether the current position is stalemate.
        return self.board.is_stalemate()
    
    def is_game_over(self):
        # Check whether the game has ended.
        return self.board.is_game_over(claim_draw=True)
    
    def get_game_result(self):
        # Return the game result.
        outcome = self.board.outcome(claim_draw=True)
        if outcome is None: return None
        return outcome.result()
    
    def display_board(self):
        # Display the current board.
        print(self.board)