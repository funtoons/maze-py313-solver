# Fastest Python 3.13 Maze Shortest-Path Solver

![make.fun](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)
![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/funtoons/maze-py313-solver/rank.svg)
![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/funtoons/maze-py313-solver/reward.svg)

Entry for the [make.fun bounty](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447).

`main.py` reads the mazes in `/input/<id>.in` and writes one shortest-path
length per maze to `/output/<id>.out`. Sparse-wall mazes use a bucket A*
(Dial) search with the Manhattan estimate; dense-wall mazes use a
bidirectional level BFS over a wall-padded byte grid.
