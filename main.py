import os


def solve_astar(maze, w):
    # Bucket A* (Dial) with the Manhattan estimate. Every step raises
    # g+h by 0 or 2, so buckets are indexed by (f - h0) // 2 and each
    # bucket is a stack: among equal f the search dives toward E first,
    # which crosses open grids in about path-length pops.
    stride = w + 1
    g = bytearray(b"#" * stride + maze.replace(b"\n", b"#") + b"#" * (stride + 1))
    s = g.index(83)
    e = g.index(69)
    g[s] = 46
    g[e] = 46
    er, ec = divmod(e, stride)
    sr, sc = divmod(s, stride)
    h0 = abs(er - sr) + abs(ec - sc)
    dist = [0] * len(g)
    dist[s] = 1
    fscore = [0] * len(g)
    fscore[s] = h0
    buckets = [[s]]
    f = h0
    bi = 0
    while bi < len(buckets):
        bucket = buckets[bi]
        while bucket:
            c = bucket.pop()
            if fscore[c] != f:
                continue
            gc = dist[c] - 1
            if c == e:
                return gc
            r, co = divmod(c, stride)
            ng = gc + 1
            n = c + 1
            if g[n] == 46 and (not dist[n] or ng < dist[n] - 1):
                dist[n] = ng + 1
                nf = f if co < ec else f + 2
                fscore[n] = nf
                idx = (nf - h0) >> 1
                while idx >= len(buckets):
                    buckets.append([])
                buckets[idx].append(n)
            n = c - 1
            if g[n] == 46 and (not dist[n] or ng < dist[n] - 1):
                dist[n] = ng + 1
                nf = f if co > ec else f + 2
                fscore[n] = nf
                idx = (nf - h0) >> 1
                while idx >= len(buckets):
                    buckets.append([])
                buckets[idx].append(n)
            n = c + stride
            if g[n] == 46 and (not dist[n] or ng < dist[n] - 1):
                dist[n] = ng + 1
                nf = f if r < er else f + 2
                fscore[n] = nf
                idx = (nf - h0) >> 1
                while idx >= len(buckets):
                    buckets.append([])
                buckets[idx].append(n)
            n = c - stride
            if g[n] == 46 and (not dist[n] or ng < dist[n] - 1):
                dist[n] = ng + 1
                nf = f if r > er else f + 2
                fscore[n] = nf
                idx = (nf - h0) >> 1
                while idx >= len(buckets):
                    buckets.append([])
                buckets[idx].append(n)
        bi += 1
        f += 2
    return -1


def solve(maze):
    w = maze.find(b"\n")
    if w < 0:
        w = len(maze)
    # Sparse walls: A* dives almost straight to E. Dense walls (perfect
    # mazes, serpentines): the estimate misleads, bidirectional BFS wins.
    cells = len(maze) - maze.count(b"\n")
    if maze.count(b"#") * 10 < cells * 3:
        return solve_astar(maze, w)
    stride = w + 1
    # Pad with a wall row above and below; the newline between rows becomes
    # a wall column, so every neighbour offset stays inside the buffer and
    # no move can wrap around an edge.
    g = bytearray(b"#" * stride + maze.replace(b"\n", b"#") + b"#" * (stride + 1))
    s = g.index(83)  # S
    e = g.index(69)  # E
    g[s] = 65
    g[e] = 66
    # Signed distance+1 per visited cell: positive from S, negative from E.
    dist = [0] * len(g)
    dist[s] = 1
    dist[e] = -1
    front_a = [s]
    front_b = [e]
    da = 0
    db = 0
    best = -1
    while front_a and front_b:
        if len(front_a) <= len(front_b):
            da += 1
            mark = 65
            other = 66
            front = front_a
            depth = da
            sign = 1
        else:
            db += 1
            mark = 66
            other = 65
            front = front_b
            depth = db
            sign = -1
        new = []
        append = new.append
        stored = sign * (depth + 1)
        for c in front:
            n = c - 1
            v = g[n]
            if v == 46:
                g[n] = mark
                dist[n] = stored
                append(n)
            elif v == other:
                cand = depth + abs(dist[n]) - 1
                if best < 0 or cand < best:
                    best = cand
            n = c + 1
            v = g[n]
            if v == 46:
                g[n] = mark
                dist[n] = stored
                append(n)
            elif v == other:
                cand = depth + abs(dist[n]) - 1
                if best < 0 or cand < best:
                    best = cand
            n = c - stride
            v = g[n]
            if v == 46:
                g[n] = mark
                dist[n] = stored
                append(n)
            elif v == other:
                cand = depth + abs(dist[n]) - 1
                if best < 0 or cand < best:
                    best = cand
            n = c + stride
            v = g[n]
            if v == 46:
                g[n] = mark
                dist[n] = stored
                append(n)
            elif v == other:
                cand = depth + abs(dist[n]) - 1
                if best < 0 or cand < best:
                    best = cand
        if sign > 0:
            front_a = new
        else:
            front_b = new
        if best >= 0 and da + db >= best - 1:
            return best
    return best


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    answers = [str(solve(m)) for m in data.rstrip(b"\n").split(b"\n\n")]
    out = "/output/" + name.rsplit(".", 1)[0] + ".out"
    with open(out, "w") as f:
        f.write("\n".join(answers) + "\n")


main()
