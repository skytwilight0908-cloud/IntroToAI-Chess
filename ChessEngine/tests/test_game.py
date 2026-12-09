import chess
from game.chess_game import ChessGame


def test_initial_board():
    game = ChessGame()
    assert game.get_board().fen() == chess.Board().fen()


def test_initial_legal_moves():
    game = ChessGame()
    moves = game.get_legal_moves()
    assert len(moves) == 20


def test_make_valid_move():
    game = ChessGame()
    move = chess.Move.from_uci("e2e4")

    assert game.make_move(move)
    assert game.get_board().piece_at(chess.E4) == chess.Piece(chess.PAWN, chess.WHITE)


def test_make_invalid_move():
    game = ChessGame()
    move = chess.Move.from_uci("e2e5")

    assert not game.make_move(move)


def test_undo_move():
    game = ChessGame()
    original_fen = game.get_board().fen()

    move = chess.Move.from_uci("e2e4")
    game.make_move(move)

    assert game.undo_move()
    assert game.get_board().fen() == original_fen


def test_turn_switch():
    game = ChessGame()
    assert game.get_board().turn == chess.WHITE

    game.make_move(chess.Move.from_uci("e2e4"))
    assert game.get_board().turn == chess.BLACK


if __name__ == "__main__":
    test_initial_board()
    test_initial_legal_moves()
    test_make_valid_move()
    test_make_invalid_move()
    test_undo_move()
    test_turn_switch()

    print("All tests passed!")
