import chess
import time

from engine.minimax import Minimax
from engine.alpha_beta import AlphaBeta
from engine.evaluation import Evaluation

board = chess.Board()
depth = 4

# ---------- Minimax ----------
mini = Minimax(Evaluation())

start = time.perf_counter()

score1 = mini.negamax(board, depth)

end = time.perf_counter()

print("=== Minimax ===")
print("Score:", score1)
print("Nodes:", mini.nodes)
print("Time:", round(end - start, 3), "seconds")


# ---------- Alpha-Beta ----------
ab = AlphaBeta(Evaluation())

start = time.perf_counter()

score2 = ab.negamax(
    board,
    depth,
    float("-inf"),
    float("inf")
)

end = time.perf_counter()

print("\n=== Alpha-Beta ===")
print("Score:", score2)
print("Nodes:", ab.nodes)
print("Cutoffs:", ab.cutoffs)
print("Time:", round(end - start, 3), "seconds")