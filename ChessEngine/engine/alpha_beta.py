import chess

class AlphaBeta:
    def __init__(self, evaluator):
        self.evaluator = evaluator
        self.nodes = 0
        self.cutoffs = 0
    
    def _evaluate_position(self, board):
        if board.is_checkmate():
            score = self.evaluator.evaluate(board)
        elif board.is_game_over():
            return 0
        else:
            score = self.evaluator.evaluate(board)
        if board.turn == chess.WHITE:
            return score
        return -score
    
    def negamax(self, board, depth, alpha, beta):

        self.nodes += 1

        if depth == 0 or board.is_game_over():
            return self._evaluate_position(board)

        best = float("-inf")

        for move in board.legal_moves:

            board.push(move)

            try: score = -self.negamax(board,depth - 1,-beta,-alpha)

            finally: board.pop()
            best = max(best, score)
            alpha = max(alpha, score)
            if alpha >= beta:
                self.cutoffs += 1
                break
        return best

    def search(self, board, depth):

        self.nodes = 0
        self.cutoffs = 0

        alpha = float("-inf")
        beta = float("inf")

        best_move = None
        best_score = float("-inf")

        for move in board.legal_moves:

            board.push(move)

            score = -self.negamax(board,depth - 1,-beta,-alpha)

            board.pop()

            if score > best_score:
                best_score = score
                best_move = move

            alpha = max(alpha, score)

        return best_move