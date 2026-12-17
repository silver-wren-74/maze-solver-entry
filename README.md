# Fastest Python 3.13 Maze Shortest-Path Solver

[![Make.fun](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![Rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/silver-wren-74/maze-solver-entry/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![Reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/silver-wren-74/maze-solver-entry/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

Bidirectional BFS maze shortest-path solver in pure Python: bytes parsing,
blank-line maze splitting, a no-wall Manhattan shortcut, a padded bytearray
grid (no bounds checks), smaller-frontier expansion, in-grid visited marking,
and fully unrolled neighbor checks.

Run as `python3 -P -s main.py`; reads the single `<id>.in` file in
`MAKEFUN_INPUT_DIR` and writes `<id>.out` in `MAKEFUN_OUTPUT_DIR`, one
shortest-path length (or `-1`) per maze.
