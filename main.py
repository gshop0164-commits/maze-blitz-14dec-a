import os

# Variant A: layer-by-layer BFS over a flat grid padded with walls.
# Padding removes every bounds check from the inner loop; a bytearray
# marks walls and visited cells with the same flag. The padded grid
# is filled row by row with bytes.translate slice assignments (in C)
# rather than a Python loop over every cell.

# bytes.translate table: '#' (35) -> 1, everything else -> 0.
_TABLE = bytes(1 if i == 35 else 0 for i in range(256))


def solve(data):
    tokens = data.split()
    t = int(tokens[0])
    idx = 1
    answers = []
    for _ in range(t):
        rows = int(tokens[idx])
        cols = int(tokens[idx + 1])
        idx += 2
        width = cols + 2
        grid = b"".join(tokens[idx:idx + rows])
        idx += rows
        # 1 = blocked (wall or already visited), 0 = open and unvisited.
        blocked = bytearray(b"\x01" * ((rows + 2) * width))
        table = _TABLE
        for r in range(rows):
            base = (r + 1) * width + 1
            blocked[base:base + cols] = grid[r * cols:(r + 1) * cols].translate(table)
        s = grid.find(83)  # 'S'
        e = grid.find(69)  # 'E'
        start = (s // cols + 1) * width + (s % cols) + 1
        goal = (e // cols + 1) * width + (e % cols) + 1
        blocked[start] = 1
        frontier = [start]
        dist = 0
        answer = -1
        while frontier:
            if goal in frontier:
                answer = dist
                break
            nxt = []
            append = nxt.append
            for pos in frontier:
                nb = pos - width
                if not blocked[nb]:
                    blocked[nb] = 1
                    append(nb)
                nb = pos + width
                if not blocked[nb]:
                    blocked[nb] = 1
                    append(nb)
                nb = pos - 1
                if not blocked[nb]:
                    blocked[nb] = 1
                    append(nb)
                nb = pos + 1
                if not blocked[nb]:
                    blocked[nb] = 1
                    append(nb)
            frontier = nxt
            dist += 1
        answers.append(str(answer))
    return "\n".join(answers) + "\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as fh:
        fh.write(solve(data))


if __name__ == "__main__":
    main()
