# Shortest Path Blitz — Fastest Solver

[![entry](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/cocolats18-svg/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6-entry/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/cocolats18-svg/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6-entry/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

A fast single-source shortest-path solver for large sparse directed
graphs with non-negative integer edge weights, written in pure
Python 3.13 (standard library only).

## How it works

`main.py` runs Dijkstra's algorithm with a binary heap (`heapq`),
once per **distinct query source** — never once per query.
Identical `(s, t)` pairs are answered once and reused. Each run
stops as soon as every target asked from that source has been
settled, so it never explores past the last target it needs.

Distances live in flat lists stamped by a per-source generation
counter, so starting a new source costs O(reach), never O(N).
Weights are exact Python integers throughout — no floats — so
path totals past 2^53 stay exact. Parallel edges, self-loops and
zero-weight edges (including zero cycles) are all handled;
`s == t` answers 0 and unreachable targets answer -1.

## How it runs

File I/O only — stdin is not read and stdout is not used. The
solver reads the case from `/input/<id>.in` (or
`$MAKEFUN_INPUT_DIR`) and writes the answers, one per query in
input order, to `/output/<id>.out` (or `$MAKEFUN_OUTPUT_DIR`):

```
python3.13 main.py
```

## License

MIT — see [LICENSE](LICENSE).
