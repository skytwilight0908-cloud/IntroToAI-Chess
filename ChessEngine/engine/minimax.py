import chess


class Minimax:

    def __init__(self, evaluator):
        self.evaluator = evaluator

    def _evaluate_position(self, board):
        # Evaluate a position from the perspective of the player whose turn it is.

        # Checkmate: use the evaluator's mate score.
        if board.is_checkmate(): score = self.evaluator.evaluate(board)
        # Any other completed game is treated as a draw.
        elif board.is_game_over(): return 0
        else: score = self.evaluator.evaluate(board)

        # Convert White-relative score to side-to-move score.
        if board.turn == chess.WHITE: return score
        return -score

    def negamax(self, board, depth):
        # Return the best achievable score for the current player using NegaMax.

        # Base case: maximum search depth reached or the game has ended.
        if depth == 0 or board.is_game_over(): return self._evaluate_position(board)
        best_score = float("-inf")

        for move in board.legal_moves:
            board.push(move)

            try: score = -self.negamax(board, depth - 1)
            finally: board.pop()

            best_score = max(best_score, score)

        return best_score

    def search(self, board, depth):
        # Find the best move for the current player.

        if depth < 1: raise ValueError("Search depth must be at least 1.")
        if board.is_game_over(): return None, self._evaluate_position(board)

        best_move = None
        best_score = float("-inf")

        for move in board.legal_moves:
            board.push(move)

            try: score = -self.negamax(board, depth - 1)
            finally: board.pop()

            if score > best_score:
                best_score = score
                best_move = move

        return best_move, best_score

    def get_best_move(self, board, depth):
        # Return only the best move.
        best_move, _ = self.search(board, depth)
        return best_move
