"""Shortest Path Blitz solver.

Dijkstra with a binary heap, once per distinct query source, stopping
as soon as every target asked from that source is settled. Identical
(s, t) pairs are answered once. Exact integer weights throughout;
no floats anywhere, so totals past 2**53 stay exact.

Speed notes: distances live in flat lists stamped by a per-source
generation counter, so a new source costs O(reach), never O(N);
target nodes are stamped the same way, so the early-stop check in
the hot loop is a single list comparison.
"""

import os
from heapq import heappush, heappop


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    in_files = os.listdir(in_dir)
    name = in_files[0]
    in_path = os.path.join(in_dir, name)
    out_path = os.path.join(out_dir, name.rsplit(".in", 1)[0] + ".out")

    with open(in_path, "rb") as f:
        nums = list(map(int, f.read().split()))
    n, m, q = nums[0], nums[1], nums[2]

    # Adjacency: flat list of (neighbour, weight) per node.
    adj = [[] for _ in range(n)]
    idx = 3
    for _ in range(m):
        adj[nums[idx]].append((nums[idx + 1], nums[idx + 2]))
        idx += 3

    # One pass over the queries: group distinct (s, t) pairs by source.
    # qpair[i] maps query i to its pair slot; ans holds one slot per pair.
    by_src = {}
    pair_id = {}
    qpair = [0] * q
    npairs = 0
    for qi in range(q):
        s = nums[idx]
        t = nums[idx + 1]
        idx += 2
        key = (s, t)
        pid = pair_id.get(key)
        if pid is None:
            pid = npairs
            npairs += 1
            pair_id[key] = pid
            by_src.setdefault(s, []).append((t, pid))
        qpair[qi] = pid

    ans = [-1] * npairs
    dist = [0] * n
    seen = [0] * n
    tgt = [0] * n
    gen = 0
    push = heappush
    pop = heappop

    for s, tps in by_src.items():
        # s == t answers 0 at once; the rest are this source's targets.
        todo = []
        for t, pid in tps:
            if t == s:
                ans[pid] = 0
            else:
                todo.append((t, pid))
        if not todo:
            continue
        gen += 1
        for t, _ in todo:
            tgt[t] = gen
        remaining = len(todo)
        dist[s] = 0
        seen[s] = gen
        heap = [(0, s)]
        while heap:
            d, u = pop(heap)
            if seen[u] != gen or dist[u] != d:
                continue
            if tgt[u] == gen:
                remaining -= 1
                if remaining == 0:
                    break
            du = d
            for v, w in adj[u]:
                nd = du + w
                if seen[v] != gen or nd < dist[v]:
                    dist[v] = nd
                    seen[v] = gen
                    push(heap, (nd, v))
        for t, pid in todo:
            if seen[t] == gen:
                ans[pid] = dist[t]

    out = "\n".join(str(ans[pid]) for pid in qpair) + "\n"
    with open(out_path, "w") as f:
        f.write(out)


if __name__ == "__main__":
    main()
