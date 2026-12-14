# Maze Blitz 14 Dec A — padded flat BFS

[![make.fun competition](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/gshop0164-commits/maze-blitz-14dec-a/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/gshop0164-commits/maze-blitz-14dec-a/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Entry for the make.fun bounty "64-Maze Blitz: Fastest Python Solver Wins".

`main.py` (Python 3.13, standard library only) reads the batch of mazes
from the only file in `/input` (or `MAKEFUN_INPUT_DIR`) and writes one
answer per maze to `/output` (or `MAKEFUN_OUTPUT_DIR`): the fewest
4-directional steps from `S` to `E`, or `-1` if unreachable.

Strategy: layer-by-layer breadth-first search over a flat grid padded
with a ring of walls, so the inner loop needs no bounds checks. Walls
and visited cells share one flag in a `bytearray`, filled row by row
with `bytes.translate` slice assignments.
