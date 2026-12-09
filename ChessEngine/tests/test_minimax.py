import chess

from engine.evaluation import Evaluation
from engine.minimax import Minimax


def test_engine_returns_legal_move():
    board = chess.Board()

    evaluator = Evaluation()
    engine = Minimax(evaluator)

    best_move = engine.get_best_move(board, depth=1)

    assert best_move is not None
    assert best_move in board.legal_moves


def test_board_is_restored_after_search():
    board = chess.Board()
    original_fen = board.fen()

    evaluator = Evaluation()
    engine = Minimax(evaluator)

    engine.search(board, depth=2)

    assert board.fen() == original_fen


def test_engine_can_play_as_black():
    board = chess.Board()

    board.push_san("e4")

    evaluator = Evaluation()
    engine = Minimax(evaluator)

    best_move = engine.get_best_move(board, depth=2)

    assert best_move is not None
    assert best_move in board.legal_moves


def test_checkmate_position_has_no_move():
    board = chess.Board(
        "7k/6Q1/5K2/8/8/8/8/8 b - - 0 1"
    )

    evaluator = Evaluation()
    engine = Minimax(evaluator)

    best_move = engine.get_best_move(board, depth=2)

    assert best_move is None


if __name__ == "__main__":
    test_engine_returns_legal_move()
    test_board_is_restored_after_search()
    test_engine_can_play_as_black()
    test_checkmate_position_has_no_move()

    print("All Minimax tests passed!")
