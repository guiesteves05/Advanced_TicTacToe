# Generalized m,n,k Game Engine & AI Bot

A Python CLI implementation of the generalized **$m,n,k$-game** board system, featuring custom grid bounds ($m \times n$), alignment target criteria ($k$), and decision-tree AI strategies. Developed for the *Fundamentals of Programming* coursework at Instituto Superior Técnico in October 2024. This was my first university project and was crucial to grasp basic concepts of programming and design.

---

## Game Rules & Overview

An **$m,n,k$-game** is an abstract board game played on an $m \times n$ grid where two players alternate placing pieces (`X` for Black / `1`, `O` for White / `-1`). Basically a advanced and scalable version of Tic-Tac-Toe or Connect-4.

* **Objective:** Align $k$ consecutive pieces horizontally, vertically, or diagonally.
* **Board Dimensions:** Configurable grid sizes $m \times n$ ($2 \le m, n \le 100$).
* **Game End:** The game concludes immediately when a player achieves $k$ in a row or when no valid moves remain (tie).

### Move Input Format
Moves are designated as a single 1-based index integer traversing the grid row-by-row (from `1` to $m \cdot n$).

---

## Key Features

* **Grid Matrix Abstractions:** Efficient evaluation of rows, columns, diagonals, and distance metrics relative to the board center.
* **Multi-tier Bot Strategies:**
  * **Easy (`facil`):** Prioritizes positional moves adjacent to existing pieces.
  * **Normal (`normal`):** Uses lookahead heuristics to evaluate offensive alignments vs. defensive blocking maneuvers.
  * **Hard (`dificil`):** Evaluates recursive simulation outcomes to maximize win/draw probabilities.

---

## Tech Stack

* **Language:** Python 3.8+
* **Concepts:** Matrix Manipulations, Heuristic Search Algorithms, Positional Scoring Functions

---

## Getting Started

### Prerequisites
* Python 3.8+

### Running the Game via Python REPL

```python
from MNKgame import jogo_mnk

# Start a game on a 3x3 board requiring 3 in a row (Classic Tic-Tac-Toe)
# Parameters: configuration tuple (m, n, k), player piece (1 for 'X', -1 for 'O'), difficulty level
jogo_mnk((3, 3, 3), 1, 'normal')
