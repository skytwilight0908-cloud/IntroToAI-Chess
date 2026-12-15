import chess
import time
import statistics

from engine.minimax import Minimax
from engine.alpha_beta import AlphaBeta
from engine.evaluation import Evaluation


POSITIONS = {
    "Starting position": chess.STARTING_FEN,
    "Opening position": "r1bqkbnr/pppp1ppp/2n5/4p3/4P3/5N2/PPPP1PPP/RNBQKB1R w KQkq - 2 3",
    "Endgame position": "6k1/5ppp/8/8/8/8/5PPP/6KQ w - - 0 1",
}

def benchmark_engine(engine, board, depth, is_alpha_beta):
    times = []
    scores = []
    
    for _ in range(3):
        start = time.perf_counter()
        if is_alpha_beta:
            score = engine.negamax(
                board,
                depth,
                float("-inf"),
                float("inf")
            )
        else:
            score = engine.negamax(board, depth)
        end = time.perf_counter()
        times.append(end - start)
        scores.append(score)

    return {
        "score": scores[-1],
        "time": statistics.median(times),
        "nodes": engine.nodes,
        "cutoffs": getattr(engine, "cutoffs", 0)
    }

def main():
    for position_name, fen in POSITIONS.items():
        print(f"\n===== {position_name} =====")
        for depth in range(1, 5):
            board = chess.Board(fen)
            minimax = Minimax(Evaluation())
            alphabeta = AlphaBeta(Evaluation())
            result1 = benchmark_engine(
                minimax, board, depth, False
            )
            result2 = benchmark_engine(
                alphabeta, board, depth, True
            )
            assert result1["score"] == result2["score"]
            
            print(f"\nDepth: {depth}")
            print(
                "Minimax:",
                result1["nodes"], "nodes,",
                round(result1["time"], 4), "seconds"
            )
            print(
                "Alpha-Beta:",
                result2["nodes"], "nodes,",
                round(result2["time"], 4), "seconds,",
                result2["cutoffs"], "cutoffs"
            )

if __name__ == "__main__":
    main()
