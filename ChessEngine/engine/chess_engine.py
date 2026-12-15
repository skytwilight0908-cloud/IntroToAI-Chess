import time
from engine.evaluation import Evaluation
from engine.minimax import Minimax
from engine.alpha_beta import AlphaBeta

class ChessEngine:
    def __init__(self, depth=2, algorithm = "alphabeta"):
        self.depth = depth
        self.evaluator = Evaluation()
        self.algorithm = None
        self.searcher = None
        self.elapsed_time = 0.0
        
        self.set_algorithm(algorithm)
    
    def set_algorithm(self, algorithm):
        algorithm = algorithm.lower().replace("-", "").replace("_", "")
        if algorithm == "minimax":
            self.searcher = Minimax(self.evaluator)
            self.algorithm = "Minimax"
        elif algorithm in ("alphabeta", "alpha beta"):
            self.searcher = AlphaBeta(self.evaluator)
            self.algorithm = "Alpha-Beta"
        else: 
            raise ValueError("Unsupported algorithm.")
    
    def get_best_move(self, board):
        return self.search(board)[0]
    
    def search(self, board):
        start_time = time.perf_counter()
        result = self.searcher.search(board, self.depth)
        self.elapsed_time = time.perf_counter() - start_time
        return result
    
    def set_depth(self, depth):
        if depth < 1:
            raise ValueError("Depth must be at least 1.")
        self.depth = depth
    
    def get_search_statistics(self):
        return {"nodes": getattr(self.searcher, "nodes", 0), 
                "cutoffs": getattr(self.searcher, "cutoffs", None), 
                "elapsed_time": self.elapsed_time}
