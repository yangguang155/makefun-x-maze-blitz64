"""Fast exact shortest-path solver for batches of grid mazes.

Input format: line 1 is T (1..64). Each maze: 'R C' then R rows of
'.' open, '#' wall, 'S' start, 'E' exit. Output one line per maze:
minimum 4-directional steps from S to E, or -1 if unreachable.

Reads /input/<id>.in -> /output/<id>.out when those files exist,
otherwise reads stdin and writes stdout (the public sample mode).
"""

import os
import sys
from collections import deque


def solve_batch(data: bytes) -> str:
    tokens = data.split()
    if not tokens:
        return ""
    # First token is T; maze rows contain no spaces, so token parsing works:
    # after T, each maze is R, C, then R row tokens.
    t = int(tokens[0])
    idx = 1
    out_lines = []
    for _ in range(t):
        if idx + 1 >= len(tokens):
            break
        rows = int(tokens[idx])
        cols = int(tokens[idx + 1])
        idx += 2
        grid = tokens[idx:idx + rows]
        idx += rows
        out_lines.append(str(solve_one(grid, rows, cols)))
    return "\n".join(out_lines)


def solve_one(grid, rows: int, cols: int) -> int:
    start = -1
    goal = -1
    walls = bytearray(rows * cols)
    for r, row in enumerate(grid):
        base = r * cols
        for c, ch in enumerate(row):
            if ch == 35:  # '#'
                walls[base + c] = 1
            elif ch == 83:  # 'S'
                start = base + c
            elif ch == 69:  # 'E'
                goal = base + c
    if start < 0 or goal < 0:
        return -1
    dist = [-1] * (rows * cols)
    dist[start] = 0
    queue = deque([start])
    last_row_start = (rows - 1) * cols
    while queue:
        cur = queue.popleft()
        d = dist[cur] + 1
        col = cur % cols
        # left
        if col > 0:
            nb = cur - 1
            if dist[nb] < 0 and not walls[nb]:
                if nb == goal:
                    return d
                dist[nb] = d
                queue.append(nb)
        # right
        if col < cols - 1:
            nb = cur + 1
            if dist[nb] < 0 and not walls[nb]:
                if nb == goal:
                    return d
                dist[nb] = d
                queue.append(nb)
        # up
        if cur >= cols:
            nb = cur - cols
            if dist[nb] < 0 and not walls[nb]:
                if nb == goal:
                    return d
                dist[nb] = d
                queue.append(nb)
        # down
        if cur < last_row_start:
            nb = cur + cols
            if dist[nb] < 0 and not walls[nb]:
                if nb == goal:
                    return d
                dist[nb] = d
                queue.append(nb)
    return dist[goal]


def main() -> None:
    input_dir = "/input"
    files = []
    if os.path.isdir(input_dir):
        files = sorted(f for f in os.listdir(input_dir) if f.endswith(".in"))
    if files:
        os.makedirs("/output", exist_ok=True)
        for name in files:
            with open(os.path.join(input_dir, name), "rb") as fh:
                result = solve_batch(fh.read())
            out_name = name[:-3] + ".out"
            with open(os.path.join("/output", out_name), "w") as fh:
                fh.write(result + "\n" if result else "")
    else:
        data = sys.stdin.buffer.read()
        result = solve_batch(data)
        if result:
            sys.stdout.write(result + "\n")


if __name__ == "__main__":
    main()
