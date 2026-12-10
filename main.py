import os


def solve(data):
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    if n == 1:
        return 0
    if m < n - 1:
        return -1
    us = nums[2::3]
    vs = nums[3::3]
    ws = nums[4::3]
    if n * n <= 2 * m:
        # Dense graph: Prim with an O(n^2) scan beats sorting every edge.
        # The matrix keeps only the lightest copy of each repeated edge.
        INF = 1 << 62
        mat = [[INF] * n for _ in range(n)]
        for u, v, w in zip(us, vs, ws):
            mu = mat[u]
            if w < mu[v]:
                mu[v] = w
                mat[v][u] = w
        dist = list(mat[0])
        dist[0] = INF
        used = bytearray(n)
        used[0] = 1
        total = 0
        for _ in range(n - 1):
            best = min(dist)
            if best == INF:
                return -1
            j = dist.index(best)
            total += best
            used[j] = 1
            dist[j] = INF
            row = mat[j]
            dist = [d if (uk or d <= r) else r for d, r, uk in zip(dist, row, used)]
        return total
    # Sparse graph: Kruskal. Sorting edge indices by weight through the
    # weight list's own getter keeps the sort in C and avoids building a
    # tuple per edge; ties never trigger endpoint comparisons.
    order = sorted(range(m), key=ws.__getitem__)
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for i in order:
        u = us[i]
        v = vs[i]
        if parent[u] == parent[v]:
            # Same parent (or a loop): certainly one component, no find needed.
            continue
        ru = u
        while parent[ru] != ru:
            ru = parent[ru]
        if parent[u] != ru:
            parent[u] = ru
        rv = v
        while parent[rv] != rv:
            rv = parent[rv]
        if parent[v] != rv:
            parent[v] = rv
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += ws[i]
            taken += 1
            if taken == need:
                return total
    return -1


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    ans = solve(data)
    out = "/output/" + name[:-3] + ".out"
    try:
        with open(out, "w") as f:
            f.write(str(ans))
    except FileNotFoundError:
        os.makedirs("/output", exist_ok=True)
        with open(out, "w") as f:
            f.write(str(ans))


main()
