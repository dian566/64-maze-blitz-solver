import os
import sys

# translate table: '#' (35) -> 1 (wall/seen), every other byte -> 0 (open/unseen)
_TAB = bytes([0] * 35 + [1] + [0] * 220)


def solve_one(rows, r, c):
    """Shortest 4-dir steps from 'S' to 'E' in one maze, or -1.

    Grid is laid out flat with stride W = c + 1; rows are joined by a '#'
    wall, with a full wall row above and below, so every neighbour index is
    always in bounds and always lands on a wall outside the maze.
    """
    w = c + 1
    pad = b"#" * w
    grid = pad + b"#".join(rows) + pad
    seen = bytearray(grid.translate(_TAB))
    s = grid.find(83)  # 'S'
    e = grid.find(69)  # 'E'
    if s == e:
        return 0
    seen[s] = 1
    q = [s]
    append = q.append
    head = 0
    d = 0
    while head < len(q):
        end = len(q)
        while head < end:
            u = q[head]
            head += 1
            # Check for 'E' when a neighbour is first reached: that is one
            # layer earlier than waiting to pop it, so the search stops as
            # soon as the shortest path is found instead of finishing the
            # layer that holds 'E'.
            v = u - 1
            if v == e:
                return d + 1
            if not seen[v]:
                seen[v] = 1
                append(v)
            v = u + 1
            if v == e:
                return d + 1
            if not seen[v]:
                seen[v] = 1
                append(v)
            v = u - w
            if v == e:
                return d + 1
            if not seen[v]:
                seen[v] = 1
                append(v)
            v = u + w
            if v == e:
                return d + 1
            if not seen[v]:
                seen[v] = 1
                append(v)
        d += 1
    return -1


def main():
    in_path = None
    out_path = None
    if len(sys.argv) > 2:
        in_path, out_path = sys.argv[1], sys.argv[2]
    elif len(sys.argv) > 1:
        in_path = sys.argv[1]
    else:
        try:
            names = [n for n in os.listdir("/input") if n.endswith(".in")]
        except OSError:
            names = []
        if names:
            in_path = "/input/" + names[0]
            out_path = "/output/" + names[0][:-3] + ".out"

    if in_path is not None:
        with open(in_path, "rb") as f:
            data = f.read()
    else:
        data = sys.stdin.buffer.read()

    toks = data.split()
    t = int(toks[0])
    i = 1
    out = []
    for _ in range(t):
        r = int(toks[i])
        c = int(toks[i + 1])
        i += 2
        out.append(str(solve_one(toks[i:i + r], r, c)))
        i += r

    text = "\n".join(out) + "\n"
    if out_path is not None:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w") as f:
            f.write(text)
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
