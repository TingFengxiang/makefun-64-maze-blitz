#!/usr/bin/env python3
"""Entry for make.fun "64-Maze Blitz" bounty.

Reads T mazes (R C, then R rows of '.', '#', 'S', 'E') and writes one line
per maze: the minimum number of 4-directional steps from S to E, or -1 if
unreachable. In grading the batch comes from /input/<id>.in and answers go
to /output/<id>.out; stdin/stdout are only a local-preview fallback.
"""
import os
import sys
from collections import deque


WALL = 35  # ord('#')


def solve_maze(grid, rows, cols, start, end):
    """Breadth-first search on a flat grid of bytes.

    Neighbours are tried in one loop over the four offsets, which keeps
    the step logic in a single place; the exit is returned the moment it
    is first reached, so no extra nodes are explored.
    """
    if start == end:
        return 0
    dist = [-1] * (rows * cols)
    dq = deque([start])
    dist[start] = 0
    while dq:
        cur = dq.popleft()
        d = dist[cur] + 1
        r, c = divmod(cur, cols)
        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                nb = nr * cols + nc
                if grid[nb] != WALL and dist[nb] < 0:
                    if nb == end:
                        return d
                    dist[nb] = d
                    dq.append(nb)
    return -1


def read_input():
    """Return (text, output_path); output_path None means stdout preview."""
    try:
        names = [n for n in sorted(os.listdir("/input")) if n.endswith(".in")]
    except OSError:
        names = []
    if names:
        with open(os.path.join("/input", names[0]), encoding="utf-8") as f:
            return f.read(), os.path.join("/output", names[0][:-3] + ".out")
    return sys.stdin.read(), None


def main():
    text, out_path = read_input()
    lines = text.splitlines()
    t = int(lines[0].split()[0])
    idx = 1
    out = []
    for _ in range(t):
        while idx < len(lines) and not lines[idx].strip():
            idx += 1
        r, c = map(int, lines[idx].split())
        idx += 1
        grid = bytearray()
        start = end = -1
        for row in range(r):
            raw = lines[idx].rstrip("\n")
            idx += 1
            grid += raw.encode()[:c]
            if 83 in grid[-c:]:
                start = (row * c) + raw.index("S")
            if 69 in grid[-c:]:
                end = (row * c) + raw.index("E")
        out.append(str(solve_maze(bytes(grid), r, c, start, end)))
    result = "\n".join(out) + "\n"
    if out_path:
        os.makedirs("/output", exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(result)
    else:
        sys.stdout.write(result)


if __name__ == "__main__":
    main()
