import chess
from engine.evaluation import Evaluation


def test_initial_position():
    evaluator = Evaluation()
    board = chess.Board()
    assert evaluator.evaluate(board) == 0


def test_white_has_extra_pawn():
    evaluator = Evaluation()
    board = chess.Board()
    board.remove_piece_at(chess.A7)
    assert evaluator.evaluate(board) == 100


def test_black_has_extra_rook():
    evaluator = Evaluation()
    board = chess.Board()
    board.remove_piece_at(chess.A1)
    assert evaluator.evaluate(board) == -500


def test_checkmate():
    evaluator = Evaluation()

    # Black is checkmated.
    board = chess.Board("7k/6Q1/5K2/8/8/8/8/8 b - - 0 1")
    assert evaluator.evaluate(board) == 100000


def test_stalemate():
    evaluator = Evaluation()
    board = chess.Board("7k/5Q2/6K1/8/8/8/8/8 b - - 0 1")
    assert evaluator.evaluate(board) == 0


if __name__ == "__main__":
    test_initial_position()
    test_white_has_extra_pawn()
    test_black_has_extra_rook()
    test_checkmate()
    test_stalemate()

    print("All evaluation tests passed!")
