import chess

from engine.evaluation import Evaluation
from engine.minimax import Minimax
from engine.alpha_beta import AlphaBeta


def test_alpha_beta_matches_minimax():
    evaluator = Evaluation()

    minimax = Minimax(evaluator)
    alpha_beta = AlphaBeta(evaluator)

    for depth in [1, 2, 3]:

        board = chess.Board()

        minimax_move, minimax_score = minimax.search(
            board,
            depth
        )

        alpha_beta_move, alpha_beta_score = alpha_beta.search(
            board,
            depth
        )

        assert alpha_beta_score == minimax_score

        assert alpha_beta_move in board.legal_moves
        assert minimax_move in board.legal_moves

        print(
            f"Depth {depth}: "
            f"Minimax={minimax_score}, "
            f"AlphaBeta={alpha_beta_score}"
        )


def test_alpha_beta_restores_board():
    evaluator = Evaluation()
    alpha_beta = AlphaBeta(evaluator)

    board = chess.Board()
    original_fen = board.fen()

    alpha_beta.search(board, depth=3)

    assert board.fen() == original_fen


def test_alpha_beta_returns_legal_move():
    evaluator = Evaluation()
    alpha_beta = AlphaBeta(evaluator)

    board = chess.Board()

    best_move, best_score = alpha_beta.search(
        board,
        depth=3
    )

    assert best_move is not None
    assert best_move in board.legal_moves


def test_alpha_beta_statistics():
    evaluator = Evaluation()
    alpha_beta = AlphaBeta(evaluator)

    board = chess.Board()

    alpha_beta.search(board, depth=3)

    assert alpha_beta.nodes > 0
    assert alpha_beta.cutoffs > 0

    print("Nodes:", alpha_beta.nodes)
    print("Cutoffs:", alpha_beta.cutoffs)


if __name__ == "__main__":
    test_alpha_beta_matches_minimax()
    test_alpha_beta_restores_board()
    test_alpha_beta_returns_legal_move()
    test_alpha_beta_statistics()

    print("All Alpha-Beta tests passed!")
