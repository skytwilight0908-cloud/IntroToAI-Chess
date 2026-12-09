- Purpose of the project: Build a chess engine that uses the Minimax algorithm with Alpha-Beta pruning, capable of playing 
against a person and rating the board using a basic heuristic.

- Components of the project:
* Python using basic OOP techniques.
* python-chess that supports chess rules.
* Self-developed Minimax algorithm.
* Self-developed Alpha-Beta pruning algorithm.
* Material evaluation (may implement Piece-Square Tables).
* Basic UI
* A demo of a complete game.

- Development phases:
Phase 1: 
* Initialize an 8x8 chess board using python-chess.
* Manage chess pieces and board states.
* Retrieve legal moves using python-chess.
* Implement a ChessGame class to manage the game.
* Handle check, checkmate, and stalemate.
* Support special chess rules:
  * Castling
  * En passant
  * Pawn promotion
* Build a basic CLI for playing chess.
* Test the game logic.

Phase 2:
* Implement Material Evaluation.
* Implement the Minimax algorithm.
* Allow the user to choose the search depth.
* Connect the engine to the game manager.

Phase 3:
* Implement the Alpha-Beta pruning algorithm.