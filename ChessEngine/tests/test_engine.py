import chess

from engine.minimax import Minimax
from engine.alpha_beta import AlphaBeta
from engine.evaluation import Evaluation


def test_alpha_beta_vs_minimax():

    board = chess.Board()

    minimax_engine = Minimax(Evaluation())
    alphabeta_engine = AlphaBeta(Evaluation())

    depth = 3

    score1 = minimax_engine.negamax(board, depth)

    score2 = alphabeta_engine.negamax(
        board,
        depth,
        float("-inf"),
        float("inf")
    )

    print("Minimax score:", score1)
    print("AlphaBeta score:", score2)

    assert score1 == score2

if __name__ == "__main__":
    test_alpha_beta_vs_minimax()