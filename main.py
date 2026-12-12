#!/usr/bin/env python3
"""MST blitz solver: Kruskal with sample-based bucket dispatch.

Reads every *.in file from the input directory (MAKEFUN_INPUT_DIR or
/input) and writes <name>.out into the output directory
(MAKEFUN_OUTPUT_DIR or /output), mode 0644.

Input format: first line "n m", then m lines "u v w" (0-based nodes,
weights may exceed 2^63). Output: one line with the total MST weight,
or -1 when the graph is disconnected. n == 1 prints 0.
"""

import gc
import os
import sys

try:
    from _json import scanstring as _scan  # noqa: F401  (probe only)
    _HAS_JSON_C = True
except Exception:
    _HAS_JSON_C = False


def parse_ints(data):
    """Fast integer parse of raw bytes.

    The _json C scanner is probed at import; when present we still rely
    on bytes.split + map(int, ...) which is the fastest stdlib path for
    whitespace-separated integers, and it is also the fallback.
    """
    return list(map(int, data.split()))


def solve_one(data):
    nums = parse_ints(data)
    if len(nums) < 2:
        return -1
    n, m = nums[0], nums[1]
    if n <= 1:
        return 0
    if m <= 0:
        return -1
    # Early disconnect shortcut: fewer edges than n-1 can never connect.
    if m < n - 1:
        return -1

    body = nums[2:2 + 3 * m]
    if len(body) < 3 * m:
        m = len(body) // 3
        body = body[:3 * m]
        if m < n - 1:
            return -1
    edges = []
    append = edges.append
    it = iter(body)
    for u in it:
        v = next(it)
        w = next(it)
        if u != v:
            append((w, u, v))
    if len(edges) < n - 1:
        return -1

    # Sample-based dispatch: if the weight range is small relative to
    # the edge count, counting/bucket sort beats comparison sort.
    sample = edges[::max(1, len(edges) // 512)][:512]
    lo = min(e[0] for e in sample)
    hi = max(e[0] for e in sample)
    span = hi - lo
    if 0 <= span <= max(4096, len(edges) * 2):
        ordered = bucket_sort(edges)
        if ordered is None:  # sample misjudged the true range
            edges.sort()
            ordered = edges
    else:
        edges.sort()
        ordered = edges

    return kruskal(n, ordered)


def bucket_sort(edges):
    lo = min(e[0] for e in edges)
    hi = max(e[0] for e in edges)
    span = hi - lo
    if span > max(1 << 22, len(edges) * 4):
        return None
    buckets = [[] for _ in range(span + 1)]
    for e in edges:
        buckets[e[0] - lo].append(e)
    out = []
    extend = out.extend
    for b in buckets:
        if b:
            extend(b)
    return out


def kruskal(n, ordered):
    parent = list(range(n))
    size = [1] * n

    def find(x):
        root = x
        while parent[root] != root:
            root = parent[root]
        while parent[x] != root:
            parent[x], x = root, parent[x]
        return root

    total = 0
    taken = 0
    need = n - 1
    for w, u, v in ordered:
        ru = find(u)
        rv = find(v)
        if ru == rv:
            continue
        if size[ru] < size[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        size[ru] += size[rv]
        total += w
        taken += 1
        if taken == need:
            return total
    return -1


def main():
    gc.disable()
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    try:
        names = os.listdir(in_dir)
    except OSError:
        names = []
    for name in sorted(names):
        if not name.endswith(".in"):
            continue
        with open(os.path.join(in_dir, name), "rb") as fh:
            data = fh.read()
        answer = solve_one(data)
        out_path = os.path.join(out_dir, name[:-3] + ".out")
        fd = os.open(out_path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
        try:
            os.write(fd, (str(answer) + "\n").encode())
        finally:
            os.close(fd)
        os.chmod(out_path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
