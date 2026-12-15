import chess

from engine.minimax import Minimax
from engine.alpha_beta import AlphaBeta
from engine.evaluation import Evaluation

positions = [
    chess.STARTING_FEN,
    "r1bqkbnr/pppp1ppp/2n5/4p3/4P3/5N2/PPPP1PPP/RNBQKB1R w KQkq - 2 3",
    "r3k2r/pppq1ppp/2npbn2/3Np3/4P3/2N1B3/PPP2PPP/R2QKB1R w KQkq - 0 1",
    "6k1/5ppp/8/8/8/8/5PPP/6KQ w - - 0 1",
]

def test_best_moves():
    for fen in positions:
        board = chess.Board(fen)
        original_fen = board.fen()
        
        evaluator1 = Evaluation()
        evaluator2 = Evaluation()
        
        minimax = Minimax(evaluator1)
        alphabeta = AlphaBeta(evaluator2)
        
        move1, score1 = minimax.search(board, 3)
        move2, score2 = alphabeta.search(board, 3)
        
        print("\nFEN:", fen)
        print("Minimax:", move1, "Score:", score1)
        print("AlphaBeta:", move2, "Score:", score2)
        
        # Both algorithms must return the same optimal score.
        assert score1 == score2
        
        # Both moves must be legal, unless the game is over.
        if not board.is_game_over():
            assert move1 in board.legal_moves
            assert move2 in board.legal_moves
        
        # Search must not modify the original board.
        assert board.fen() == original_fen

if __name__ == "__main__":
    test_best_moves()