import chess

def test_alpha_beta_vs_minimax():

    board = chess.Board()

    minimax_engine = Minimax(Evaluation())
    alphabeta_engine = AlphaBeta(Evaluation())

    depth = 3

    score1 = minimax_engine.negamax(
        board,
        depth
    )

    score2 = alphabeta_engine.negamax(
        board,
        depth,
        float("-inf"),
        float("inf")
    )

    assert score1 == score2