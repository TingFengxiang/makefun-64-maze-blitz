#!/usr/bin/env python3
"""Entry for make.fun "64-Maze Blitz" bounty.

Reads T mazes from stdin (R C, then R rows of '.', '#', 'S', 'E') and writes
one line per maze: the minimum number of 4-directional steps from S to E,
or -1 if unreachable.
"""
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


def main():
    lines = sys.stdin.read().splitlines()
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
    sys.stdout.write("\n".join(out))


if __name__ == "__main__":
    main()
