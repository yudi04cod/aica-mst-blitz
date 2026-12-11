import os


def solve(data):
    # Parse only the header first so trivial cases skip tokenising the body.
    nl = data.find(b"\n")
    head = data[:nl].split()
    n = int(head[0])
    m = int(head[1])
    if n == 1:
        return b"0\n"
    if m < n - 1:
        return b"-1\n"
    # Pack each edge into one int: weight in the high bits, then u, then v
    # (u, v < 50000 < 2**16), so sorting the ints sorts by weight.
    # Loops (u == v) can never join a spanning tree, so drop them here.
    it = map(int, data[nl + 1:].split())
    edges = [(w << 32) | (u << 16) | v for u, v, w in zip(it, it, it) if u != v]
    edges.sort()
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for e in edges:
        u = (e >> 16) & 0xFFFF
        v = e & 0xFFFF
        # find with path halving
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += e >> 32
            taken += 1
            if taken == need:
                return str(total).encode() + b"\n"
    return b"-1\n"


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    stem = name[:-3] if name.endswith(".in") else name
    with open("/output/" + stem + ".out", "wb") as f:
        f.write(solve(data))


if __name__ == "__main__":
    main()
