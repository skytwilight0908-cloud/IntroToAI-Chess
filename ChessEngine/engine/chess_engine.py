from evaluation import Evaluation
from minimax import Minimax
from alpha_beta import AlphaBeta

class ChessEngine:
    def __init__(self, depth=2):
        self.depth = depth
        self.evaluator = Evaluation()
        self.searcher = Minimax(self.evaluator) # or AlphaBeta(self.evaluator)

    def get_best_move(self, board): return self.searcher.get_best_move(board, self.depth)

    def set_depth(self, depth):
        if depth < 1: raise ValueError("Depth must be at least 1.")
        self.depth = depth
