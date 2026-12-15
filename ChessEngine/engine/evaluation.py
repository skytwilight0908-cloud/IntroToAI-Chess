"""
General convention:
- Evaluation point > 0: Good for white
- Evaluation point < 0: Good for black
- Evaluation point = 0: Relative balance position

Evaluation consists of:
1. Material Evaluation
2. Piece-Square Tables (PST)
3. Mate Distance Scoring
"""

import chess


class Evaluation:
    # Values are in centipawns (1 pawn = 100 score point)
    PIECE_VALUES = {
        chess.PAWN: 100,
        chess.KNIGHT: 320,
        chess.BISHOP: 330,
        chess.ROOK: 500,
        chess.QUEEN: 900,
        chess.KING: 0,
    }
    """
    Piece-Square Tables.
    - Rows are ordered from rank 1 to rank 8.
    - Columns are ordered from file a to file h.
    - All tables are defined from White's perspective.
    """
    PST = {
        chess.PAWN: [
            [0,  0,  0,  0,  0,  0,  0,  0],
            [50, 50, 50, 50, 50, 50, 50, 50],
            [10, 10, 20, 30, 30, 20, 10, 10],
            [5,  5, 10, 25, 25, 10,  5,  5],
            [0,  0,  0, 20, 20,  0,  0,  0],
            [5, -5,-10,  0,  0,-10, -5,  5],
            [5, 10, 10,-20,-20, 10, 10,  5],
            [0,  0,  0,  0,  0,  0,  0,  0],
        ],
        chess.KNIGHT: [
            [-50,-40,-30,-30,-30,-30,-40,-50],
            [-40,-20,  0,  0,  0,  0,-20,-40],
            [-30,  0, 10, 15, 15, 10,  0,-30],
            [-30,  5, 15, 20, 20, 15,  5,-30],
            [-30,  0, 15, 20, 20, 15,  0,-30],
            [-30,  5, 10, 15, 15, 10,  5,-30],
            [-40,-20,  0,  5,  5,  0,-20,-40],
            [-50,-40,-30,-30,-30,-30,-40,-50],
        ],
        chess.BISHOP: [
            [-20,-10,-10,-10,-10,-10,-10,-20],
            [-10,  0,  0,  0,  0,  0,  0,-10],
            [-10,  0,  5, 10, 10,  5,  0,-10],
            [-10,  5,  5, 10, 10,  5,  5,-10],
            [-10,  0, 10, 10, 10, 10,  0,-10],
            [-10, 10, 10, 10, 10, 10, 10,-10],
            [-10,  5,  0,  0,  0,  0,  5,-10],
            [-20,-10,-10,-10,-10,-10,-10,-20],
        ],
        chess.ROOK: [
            [0,  0,  0,  5,  5,  0,  0,  0],
            [5, 10, 10, 10, 10, 10, 10,  5],
            [-5, 0,  0,  0,  0,  0,  0, -5],
            [-5, 0,  0,  0,  0,  0,  0, -5],
            [-5, 0,  0,  0,  0,  0,  0, -5],
            [-5, 0,  0,  0,  0,  0,  0, -5],
            [-5, 0,  0,  0,  0,  0,  0, -5],
            [0,  0,  0,  5,  5,  0,  0,  0],
        ],
        chess.QUEEN: [
            [-20,-10,-10, -5, -5,-10,-10,-20],
            [-10,  0,  0,  0,  0,  0,  0,-10],
            [-10,  0,  5,  5,  5,  5,  0,-10],
            [-5,   0,  5,  5,  5,  5,  0, -5],
            [0,    0,  5,  5,  5,  5,  0, -5],
            [-10,  5,  5,  5,  5,  5,  0,-10],
            [-10,  0,  5,  0,  0,  0,  0,-10],
            [-20,-10,-10, -5, -5,-10,-10,-20],
        ],
        chess.KING: [
            [-30,-40,-40,-50,-50,-40,-40,-30],
            [-30,-40,-40,-50,-50,-40,-40,-30],
            [-30,-40,-40,-50,-50,-40,-40,-30],
            [-30,-40,-40,-50,-50,-40,-40,-30],
            [-20,-30,-30,-40,-40,-30,-30,-20],
            [-10,-20,-20,-20,-20,-20,-20,-10],
            [20,  20,  0,  0,  0,  0, 20, 20],
            [20,  30, 10,  0,  0, 10, 30, 20],
        ],
    }
    # Mate score must be much greater than any normal positional score.
    MATE_SCORE = 100000
    
    def evaluate(self, board, ply=0):
        """
        Evaluate the board from White's perspective.
        Args:
            board: Current chess position.
            ply: Number of half-moves from the root search position. Used for Mate Distance Scoring.
        Returns:
            Positive score: Advantage for White.
            Negative score: Advantage for Black.
        """
        # Checkmate: the side whose turn it is has lost.
        # The larger ply is, the farther the mate is from the root.
        if board.is_checkmate():
            if board.turn == chess.WHITE:
                return -self.MATE_SCORE + ply
            return self.MATE_SCORE - ply
        # Draw positions.
        if board.is_stalemate() or board.is_insufficient_material():
            return 0
        score = 0
        
        for square in chess.SQUARES:
            piece = board.piece_at(square)
            if piece is None:
                continue
            piece_value = self.PIECE_VALUES[piece.piece_type]
            # Mirror the square for Black to use the same PST.
            if piece.color == chess.WHITE:
                pst_square = square
                sign = 1
            else:
                pst_square = chess.square_mirror(square)
                sign = -1
            file_index = chess.square_file(pst_square)
            rank_index = chess.square_rank(pst_square)
            positional_value = self.PST[piece.piece_type][rank_index][file_index]
            score += sign * (piece_value + positional_value)
        return score
