"""
General convention:
- Evaluation point > 0: Good for white
- Evaluation point < 0: Good for black
- Evaluation point = 0: Relative balance position
"""

import chess


class Evaluation:
    PIECE_VALUES = {
        chess.PAWN: 100,
        chess.KNIGHT: 320,
        chess.BISHOP: 330,
        chess.ROOK: 500,
        chess.QUEEN: 900,
        chess.KING: 0,
    }

    def evaluate(self, board):
        # Evaluate the current board position.
        if board.is_checkmate():
            if board.turn == chess.WHITE:
                return -100000
            return 100000

        if board.is_stalemate():
            return 0

        score = 0
        for square in chess.SQUARES:
            piece = board.piece_at(square)

            if piece is None:
                continue
            piece_value = self.PIECE_VALUES[piece.piece_type]

            if piece.color == chess.WHITE:
                score += piece_value
            else:
                score -= piece_value

        return score


"""
Current limitations of Evaluation: the engine currently understands only the material value of chess pieces. Therefore, situations may arise 
where:
- AI captures a piece but leaves the king vulnerable to attack; 
- AI fails to recognize a good move to control the center;
- AI cannot distinguish between good and bad knight positions; 
- AI cannot evaluate tactical factors beyond the value of the pieces.
"""
