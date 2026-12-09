# 64-Maze Blitz: Fastest Python Solver Wins

[![make.fun bounty](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/dian566/64-maze-blitz-solver/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/dian566/64-maze-blitz-solver/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github)

A fast Python 3.13 solver for the [64-Maze Blitz bounty on make.fun](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142): it reads a batch of 2D grid mazes and writes the minimum number of 4-directional steps from `S` to `E` per maze, or `-1` if unreachable.

## How it works

`main.py` runs a breadth-first search over a flat grid padded with walls:

- The whole input is read at once and split into tokens (C-level `bytes.split`).
- Each maze is laid out as one flat byte string with stride `C + 1`: rows are joined by a `#` wall, with a full wall row above and below, so every neighbour index is always in bounds and stepping off an edge lands on a wall — no bounds checks, no row/column pairs, no sets or dicts.
- Walls are turned into a `seen` bytearray in one C-level `bytes.translate` pass; the BFS itself only checks `seen[v]`, using a plain list as a queue with a head index.
- The search is layer by layer, so the depth when `E` is popped is the shortest path length.

It runs the kit's practice test (~212,000 cells) in about 0.06 s on this machine, well under the 0.75 s cap per hidden test.

## Input / output

As graded, the program reads the test batch from `/input/<id>.in` and writes its answers to `/output/<id>.out`. When run locally without those paths it reads standard input and writes to standard output, so the listing's sample check works:

```sh
python3 main.py < sample.txt | python3 check_sample.py
# Sample passed.
```

Input format: line 1 is `T` (1..64). Each maze starts with `R C`, followed by `R` lines of `C` characters (`.` open, `#` wall, `S` start, `E` exit). Output is one line per maze: the fewest steps, or `-1`.

## Files

- `main.py` — the solver (Python 3.13, standard library only)
- `sample.txt` — the public sample from the bounty brief
- `check_sample.py` — the sample checker from the brief
- `owner.json` — the entry owner's wallet
