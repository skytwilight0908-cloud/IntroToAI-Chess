# Chess Engine – AI Introduction Project

## 1. Project Overview

This project aims to develop a Chess Engine using classical Artificial Intelligence search algorithms. The engine can play chess against a human player and evaluate board positions using a heuristic evaluation function.

The main objective is to understand and implement adversarial search algorithms, particularly Minimax and Alpha-Beta Pruning, and investigate how search optimizations improve the engine's performance.

The project is developed in Python using Object-Oriented Programming (OOP) principles.

## 2. Features

- Play chess against an AI opponent through a Command-Line Interface (CLI).
- Support two search algorithms:
  - Minimax
  - Alpha-Beta Pruning
- Allow users to configure the search depth.
- Evaluate board positions using:
  - Material Evaluation
  - Piece-Square Tables (PST)
  - Mate Distance Scoring
- Apply Move Ordering to improve Alpha-Beta pruning efficiency.
- Display AI search statistics, including:
  - Number of evaluated nodes
  - Number of cutoffs (Alpha-Beta)
  - Search execution time
- Support standard chess rules, including:
  - Check and checkmate
  - Stalemate
  - Castling
  - En passant
  - Pawn promotion
- Provide a command-line interface for playing complete chess games.

## 3. Technologies and Components

| Component | Description |
|---|---|
| Python | Main programming language |
| Object-Oriented Programming | Software design approach |
| python-chess | Chess board management, legal moves, and chess rules |
| Minimax | Self-implemented adversarial search algorithm |
| Alpha-Beta Pruning | Self-implemented search optimization |
| Heuristic Evaluation | Material values and Piece-Square Tables |
| Move Ordering | Heuristic move prioritization for Alpha-Beta |

**Note:** The search algorithms and evaluation function are implemented by the project team. The `python-chess` library is used to manage chess rules and board states, rather than providing the AI decision-making logic.

## 4. Project Structure

```text
ChessEngine/
├── engine/
│   ├── alpha_beta.py
│   ├── chess_engine.py
│   ├── evaluation.py
│   └── minimax.py
│
├── game/
│   └── chess_game.py
│
├── interface/
│   └── cli.py
│
├── tests/
│   ├── benchmark.py
│   ├── test_alpha_beta.py
│   ├── test_engine.py
│   ├── test_best_move.py
│   ├── test_evaluation.py
│   ├── test_game.py
│   └── test_minimax.py
│
├── main.py
└── README.md
```

## 5. Development Phases

### Phase 1: Game Management

- Initialize and manage the chess board using `python-chess`.
- Manage chess pieces and board states.
- Retrieve legal moves.
- Implement the `ChessGame` class.
- Handle check, checkmate, and stalemate.
- Support special chess rules:
  - Castling
  - En passant
  - Pawn promotion
- Develop a basic CLI for playing chess.
- Test the game logic.

### Phase 2: Basic AI

- Implement Material Evaluation.
- Develop the Minimax algorithm.
- Allow users to configure search depth.
- Integrate the AI engine with the game manager.
- Test the engine's move selection.

### Phase 3: Search Optimization and Evaluation Improvements

- Implement Alpha-Beta Pruning.
- Integrate Move Ordering to improve pruning efficiency.
- Implement Piece-Square Tables for positional evaluation.
- Implement Mate Distance Scoring.
- Compare Minimax and Alpha-Beta performance through benchmarking.

## 6. Installation and Execution

### Requirements

- Python 3.8 or later.
- `python-chess`.

### Install dependencies

```bash
pip install python-chess
```

### Run the Chess Engine

From the project root directory:

```bash
python main.py
```

The CLI allows users to select the search algorithm and configure the search depth before starting a game.

## 7. Testing and Benchmarking

Run the test files from the project root directory:

```bash
pytest
```

Run the benchmark:

```bash
python -m tests.benchmark
```

The benchmark compares search performance using metrics such as:

- Number of evaluated nodes.
- Search execution time.
- Alpha-Beta cutoff count.

The comparison helps demonstrate the impact of Alpha-Beta Pruning and Move Ordering on search efficiency. For example, at Starting Position with Depth 4:

| Metric | Minimax | Alpha-Beta |
|---|---|---|
| Nodes | 619812 | 7194 |
| Execution time | 13.1003 s | 0.2444 s |
| Cutoffs | N/A | 1692 |

## 8. Project Scope

This project focuses on classical adversarial search techniques and heuristic evaluation in a two-player, zero-sum game.

It does not aim to develop a professional-strength chess engine. Instead, the emphasis is placed on understanding algorithmic principles, implementing search strategies, and experimentally evaluating their performance.

## 9. Authors

AI Introduction class (176273 - IT3106E) - Group 4 (Hoàng Tường Đăng, Nguyễn Quang Anh) – Hanoi University of Science and Technology.