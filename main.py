import os
import sys


def solve(data):
    n = data[0]
    m = data[1]
    need = n - 1
    if need == 0:
        return 0
    if m < need:
        return -1
    # Tolerate a truncated file: only use edges that are fully present.
    m = min(m, (len(data) - 2) // 3)
    us = data[2:2 + 3 * m:3]
    vs = data[3:3 + 3 * m:3]
    ws = data[4:4 + 3 * m:3]
    del data
    # Self-loops can never be tree edges; drop them before sorting.
    keep = [i for i in range(m) if us[i] != vs[i]]
    if len(keep) < need:
        return -1
    order = sorted(keep, key=ws.__getitem__)
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    for i in order:
        a = us[i]
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        b = vs[i]
        while parent[b] != b:
            parent[b] = parent[parent[b]]
            b = parent[b]
        if a == b:
            continue
        if size[a] < size[b]:
            a, b = b, a
        parent[b] = a
        size[a] += size[b]
        total += ws[i]
        taken += 1
        if taken == need:
            return total
    return -1


def main():
    in_dir = os.environ.get("MF_IN", "/input")
    out_dir = os.environ.get("MF_OUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(in_dir):
        if not name.endswith(".in"):
            continue
        try:
            with open(os.path.join(in_dir, name), "rb") as f:
                data = list(map(int, f.read().split()))
            res = solve(data)
        except Exception as exc:  # one bad file must not stop the others
            sys.stderr.write("skipping %s: %r\n" % (name, exc))
            continue
        with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as f:
            f.write(str(res) + "\n")


main()
