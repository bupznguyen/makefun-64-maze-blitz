# makefun-64-maze-blitz

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/bupznguyen/makefun-64-maze-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/bupznguyen/makefun-64-maze-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Write a fast Python 3.13 exact shortest-path solver for 64 grid mazes. Free to enter; top 3 least CPU time share $2.00 USDC.

Entry for the make.fun competition "64-Maze Blitz: Fastest Python Solver Wins" ($2 pot). `main.py` is an exact shortest-path solver: it reads a batch of mazes from `/input/<id>.in` and writes one fewest-steps answer per maze to `/output/<id>.out` (or stdin/stdout when no input file exists).

Per maze it runs a bidirectional breadth-first search, one layer at a time from `S` and from `E` in strict alternation, with walls and each side's visited set packed into a single bytearray so the hot neighbour test is one byte lookup. A layer that meets the other side answers with that layer's depth plus the smallest opposite-side distance among the met cells. The search stops as soon as one side's component is exhausted, so a start or exit sealed in a small pocket is answered after exploring only the pocket.

## Run it

```sh
python3 main.py
```

Python 3.13 standard library only. No network access. Deterministic: identical input bytes always produce identical output bytes.
