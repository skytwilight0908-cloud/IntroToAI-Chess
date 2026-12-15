import chess
class AlphaBeta:
    def __init__(self, evaluator):
        self.evaluator = evaluator
        self.nodes = 0
        self.cutoffs = 0
    
    def _evaluate_position(self, board, ply):
        # Evaluate the position from the perspective of the player whose turn it is.
        if board.is_checkmate():
            score = self.evaluator.evaluate(board, ply)
        elif board.is_game_over():
            return 0
        else:
            score = self.evaluator.evaluate(board, ply)
        if board.turn == chess.WHITE:
            return score
        return -score
    
    def negamax(self, board, depth, alpha, beta, ply = 0):
        # NegaMax with Alpha-Beta pruning.
        self.nodes += 1
        
        if depth == 0 or board.is_game_over():
            return self._evaluate_position(board, ply)
        
        best = float("-inf")
        
        for move in self._order_moves(board):
            board.push(move)
            
            try:
                score = -self.negamax(board, depth - 1, -beta, -alpha, ply + 1)
            finally:
                board.pop()
            best = max(best, score)
            alpha = max(alpha, score)
            if alpha >= beta:
                self.cutoffs += 1
                break
        return best
    
    def search(self, board, depth):
        # Find the best move using NegaMax with Alpha-Beta pruning. Returns: tuple: (best_move, best_score)
        # Note: This is a simplified heuristic arrangement, not the optimal Move Ordering. Specifically, it doesn't fully consider 
        # situations such as strategically disadvantageous capture moves.
        if depth < 1:
            raise ValueError("Search depth must be at least 1.")
        
        self.nodes = 0
        self.cutoffs = 0
        
        if board.is_game_over():
            return None, self._evaluate_position(board)
        
        alpha = float("-inf")
        beta = float("inf")
        
        best_move = None
        best_score = float("-inf")
        
        for move in self._order_moves(board):
            board.push(move)
            
            try:
                score = -self.negamax(board, depth - 1, -beta, -alpha, ply = 1)
            finally:
                board.pop()
            
            if score > best_score:
                best_score = score
                best_move = move
            alpha = max(alpha, score)
        
        return best_move, best_score
    
    def _order_moves(self, board):
        # Move ordering to help Alpha-Beta find good branches sooner and prune more branches.
        moves = list(board.legal_moves)
        
        def move_score(move):
            score = 0
            if board.is_capture(move):
                victim = board.piece_at(move.to_square)
                
                # En passant 
                if board.is_en_passant(move):
                    victim_value = 100
                else:
                    victim_value = (self.evaluator.PIECE_VALUES[victim.piece_type] if victim else 0)
                
                attacker = board.piece_at(move.from_square)
                attacker_value = (self.evaluator.PIECE_VALUES[attacker.piece_type] if attacker else 0)
                
                score += 10 * victim_value - attacker_value
            
            if move.promotion:
                score += self.evaluator.PIECE_VALUES[move.promotion]
            
            if board.gives_check(move):
                score += 50
            
            return score
        
        return sorted(moves, key = move_score, reverse = True)
    
    def get_best_move(self, board, depth):
        # Return only the best move
        best_move, _ = self.search(board, depth)
        return best_move