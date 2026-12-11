[![Shortest Path Blitz: Fastest Solver Wins](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![Rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/bigmaster959-new/shortest-path-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![Reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/bigmaster959-new/shortest-path-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

# Shortest Path Blitz

A fast single-source shortest path solver for the [Shortest Path Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) competition on make.fun.

## How it works

`main.py` (Python 3.13, standard library only) reads one test case from
`/input/<id>.in` (or `$MAKEFUN_INPUT_DIR`) and writes one answer per line to
`/output/<id>.out` (or `$MAKEFUN_OUTPUT_DIR`). Standard input/output are not
used.

Input format: `N M Q`, then `M` directed edges `u v w`, then `Q` queries
`s t`. Nodes are `0..N-1`, weights are exact integers up to `10^12`. The
answer for a query is the least total weight from `s` to `t`, or `-1` if
unreachable (`s == t` gives `0`).

Design (own work):

- Queries are grouped by source; one Dijkstra run answers every query from
  that source, and the run stops as soon as all of that source's distinct
  targets are settled.
- Distances live in one reused list, reset to infinity for the nodes a run
  visited, so a run never pays O(N) to (re)initialise distances — this
  matters on the many-sources tests (hundreds of sources over small graphs).
- Targets are marked with a per-source stamp array, so the per-pop "is this
  a target?" test is one array lookup, not a dict lookup.
- Exact Python ints throughout (answers can pass 2^53); zero-weight edges
  and self-loops are handled by plain Dijkstra.
- Fast I/O: the whole file is split and converted with `map(int, ...)`,
  answers are joined once and written in a single write.

## Verification

- Official `grade-local`: **100/100 points, 4/4 dev examples passed**
  (ex1-brief, ex2-edges, ex3-single, p1-practice).
- Random cross-check against an independent naive per-query Dijkstra:
  30 trials (graphs 1–60 nodes, weights 0/1/2/3/10/10^9/10^12, self-loops,
  parallel edges, s==t, unreachable), **0 failures**.
- Hidden-size stress (local sandbox, slower than the grader):
  practice 0.27–0.28s (cap 1.6s); max-bounds 25k/60k/50k queries 0.80–0.83s
  (cap 1.65s); fan-out 21k/52k/10k queries 1.16–1.18s median (cap 1.65s);
  many-sources 291 sources 0.26–0.29s; no-edges 0.08s (cap 0.6s).

## License

MIT. See [LICENSE](LICENSE).
