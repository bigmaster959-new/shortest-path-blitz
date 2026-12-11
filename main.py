#!/usr/bin/env python3
"""Shortest Path Blitz solver: fast Dijkstra, once per distinct source.

Design (own work, standard library only, deterministic):
  * Reads the single case file in /input (or $MAKEFUN_INPUT_DIR),
    writes answers to /output (or $MAKEFUN_OUTPUT_DIR).
  * Queries are grouped by source; one Dijkstra run answers every
    query from that source, and the run stops as soon as all of that
    source's distinct targets are settled.
  * Distances live in one reused list, reset to infinity for the nodes
    a run visited, so a run never pays O(N) to (re)initialise distances
    -- this matters on the many-sources tests (hundreds of sources over
    small graphs).
  * Targets are marked with the same stamp trick, so the per-pop
    "is this a target?" test is one array lookup, not a dict lookup.
  * Exact Python ints throughout (answers can pass 2**53); zero-weight
    edges and self-loops are handled by plain Dijkstra.
  * Fast I/O: the whole file is split and converted with map(int, ...),
    answers are joined once and written in a single write.
"""

import os
from heapq import heappush, heappop


def main():
    # The grader mounts the case under /input and expects /output;
    # under grade-local's process driver those directories arrive via
    # MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR env vars instead.
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = sorted(n for n in os.listdir(input_dir) if n.endswith(".in"))
    name = names[0]
    in_path = os.path.join(input_dir, name)
    out_path = os.path.join(output_dir, name[:-3] + ".out")
    os.makedirs(output_dir, exist_ok=True)

    with open(in_path, "rb") as f:
        a = list(map(int, f.read().split()))
    n = a[0]
    m = a[1]
    q = a[2]

    adj = [[] for _ in range(n)]
    i = 3
    for _ in range(m):
        adj[a[i]].append((a[i + 1], a[i + 2]))
        i += 3

    # Group queries by source; per source, target -> list of query indices.
    by_src = {}
    for qi in range(q):
        s = a[i]
        t = a[i + 1]
        i += 2
        d = by_src.get(s)
        if d is None:
            by_src[s] = {t: [qi]}
        else:
            lst = d.get(t)
            if lst is None:
                d[t] = [qi]
            else:
                lst.append(qi)

    ans = [""] * q
    INF = 1 << 62
    dist = [INF] * n
    is_tgt = [0] * n
    stamp = 0
    push = heappush
    pop = heappop

    for s, tgt in by_src.items():
        stamp += 1
        # No outgoing edges: only s == t is reachable (distance 0).
        if not adj[s]:
            for t, idxs in tgt.items():
                v = "0" if t == s else "-1"
                for qi in idxs:
                    ans[qi] = v
            continue
        # Every query from this source asks for the source itself.
        if len(tgt) == 1 and s in tgt:
            for qi in tgt[s]:
                ans[qi] = "0"
            continue
        for t in tgt:
            is_tgt[t] = stamp
        remaining = len(tgt)
        heap = [(0, s)]
        dist[s] = 0
        visited = [s]
        while heap:
            du, u = pop(heap)
            if du != dist[u]:
                continue
            if is_tgt[u] == stamp:
                v = str(du)
                for qi in tgt[u]:
                    ans[qi] = v
                remaining -= 1
                if remaining == 0:
                    break
            for v, w in adj[u]:
                nd = du + w
                if nd < dist[v]:
                    if dist[v] == INF:
                        visited.append(v)
                    dist[v] = nd
                    push(heap, (nd, v))
        for v in visited:
            dist[v] = INF
        if remaining:
            for t, idxs in tgt.items():
                if ans[idxs[0]] == "":
                    for qi in idxs:
                        ans[qi] = "-1"

    with open(out_path, "w") as f:
        f.write("\n".join(ans) + "\n")


main()
