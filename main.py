import os

TRANS = bytes.maketrans(b".SE", b"\x00\x00\x00")


def solve(block):
    rows = block.split(b"\n")
    w = len(rows[0])
    h = len(rows)
    flat = b"".join(rows)
    s = flat.find(83)
    e = flat.find(69)
    if b"#" not in flat:
        return abs(s // w - e // w) + abs(s % w - e % w)
    stride = w + 2
    grid = bytearray(b"#") * (stride * (h + 2))
    flat = flat.translate(TRANS)
    for y in range(h):
        start = (y + 1) * stride + 1
        grid[start:start + w] = flat[y * w:(y + 1) * w]
    sp = (s // w + 1) * stride + s % w + 1
    ep = (e // w + 1) * stride + e % w + 1
    grid[sp] = 1
    grid[ep] = 2
    dist = [0] * len(grid)
    fa, fb = [sp], [ep]
    da = db = 0
    ma, mb = 1, 2
    best = -1
    while fa and fb:
        if len(fa) > len(fb):
            fa, fb = fb, fa
            da, db = db, da
            ma, mb = mb, ma
        nd = da + 1
        nxt = []
        append = nxt.append
        g = grid
        d = dist
        st = stride
        for p in fa:
            n = p + 1
            v = g[n]
            if v == 0:
                g[n] = ma
                d[n] = nd
                append(n)
            elif v == mb:
                total = nd + d[n]
                if best < 0 or total < best:
                    best = total
            n = p - 1
            v = g[n]
            if v == 0:
                g[n] = ma
                d[n] = nd
                append(n)
            elif v == mb:
                total = nd + d[n]
                if best < 0 or total < best:
                    best = total
            n = p + st
            v = g[n]
            if v == 0:
                g[n] = ma
                d[n] = nd
                append(n)
            elif v == mb:
                total = nd + d[n]
                if best < 0 or total < best:
                    best = total
            n = p - st
            v = g[n]
            if v == 0:
                g[n] = ma
                d[n] = nd
                append(n)
            elif v == mb:
                total = nd + d[n]
                if best < 0 or total < best:
                    best = total
        fa = nxt
        da = nd
        if best >= 0 and da + db + 1 >= best:
            return best
    return best


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    blocks = [b for b in data.strip(b"\n").split(b"\n\n") if b]
    out = "\n".join(str(solve(b)) for b in blocks) + "\n"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name.rsplit(".", 1)[0] + ".out"), "w") as f:
        f.write(out)


if __name__ == "__main__":
    main()
