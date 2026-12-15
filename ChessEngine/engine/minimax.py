import chess
class Minimax:
    def __init__(self, evaluator):
        self.evaluator = evaluator
        self.nodes = 0
    
    def _evaluate_position(self, board, ply):
        # Evaluate a position from the perspective of the player whose turn it is.
        # Checkmate: use the evaluator's mate score.
        if board.is_checkmate():
            score = self.evaluator.evaluate(board, ply)
        # Any other completed game is treated as a draw.
        elif board.is_game_over():
            return 0
        else:
            score = self.evaluator.evaluate(board, ply)
        # Convert White-relative score to side-to-move score.
        if board.turn == chess.WHITE:
            return score
        return -score
    
    def negamax(self, board, depth, ply = 0):
        # Return the best achievable score for the current player using NegaMax.
        self.nodes += 1
        # Base case: maximum search depth reached or the game has ended.
        if depth == 0 or board.is_game_over():
            return self._evaluate_position(board, ply)
        best_score = float("-inf")
    
        for move in board.legal_moves:
            board.push(move)
            
            try:
                score = -self.negamax(board, depth - 1, ply + 1)
            finally:
                board.pop()
            
            best_score = max(best_score, score)
        return best_score
    
    def search(self, board, depth):
        best_move = None
        best_score = float("-inf")
        
        for move in board.legal_moves:
            board.push(move)
            
            try:
                score = -self.negamax(board, depth - 1, ply = 1)
            finally:
                board.pop()
            
            if score > best_score:
                best_score = score
                best_move = move
        
        return best_move, best_score
    
    def get_best_move(self, board, depth):
        # Return only the best move.
        best_move, _ = self.search(board, depth)
        return best_move
