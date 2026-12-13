import sys
import heapq
from collections import deque
inputs = [l.strip() for l in open('2026/10/second.txt').readlines()]
# get regions

grids = []

grid = []

for line in inputs:
    if len(line) == 0:
        grids.append(grid)
        grid = []
        continue
    grid.append(line)
if grid:
    grids.append(grid)
DIRS = [(0, 1), (0, -1), (1, 0), (-1, 0)]
KEY_MAP = {
    'd': 0,
    'a': 1,
    's': 2,
    'w': 3,
}

print(grids)

def print_graph(grid, state):
    R = len(grid)
    C = len(grid[0])
    for r in range(R):
        for c in range(C):
            p = (r, c)
            if p in state:
                print('@', end='')
            elif grid[r][c] == '@':
                print('.', end='')
            else:
                print(grid[r][c], end='')
        print()


def solve_grid(grid):
    R = len(grid)
    C = len(grid[0])
    # for line in grid:
    #     print(line)
    graph = {}
    robots = set()
    shelters = set()
    for r in range(R):
        for c in range(C):
            p = (r, c)
            if grid[r][c] == '#':
                continue
            if grid[r][c] == '@':
                robots.add(p)
            if grid[r][c] == 'S':
                shelters.add(p)
            neighbors = []
            for d in DIRS:
                nr, nc = (r+d[0], c+d[1])
                if grid[nr][nc] == '#':
                    neighbors.append(None)
                else:
                    neighbors.append((nr, nc))
            graph[p] = neighbors
    state = tuple(sorted(robots))
    seen = {}
    move = 0
    while True:
        print_graph(grid, state)
        if state in seen and seen[state] < move:
            move = seen[state]
        else:
            seen[state] = move
        print(move)
        d_key = input()
        while d_key not in KEY_MAP:
            d_key = input()
        d = KEY_MAP[d_key]
        new_robots = set()
        for robot in state:
            if graph[robot][d]:
                new_robots.add(graph[robot][d])
            else:
                new_robots.add(robot)
        state = tuple(sorted(new_robots))
        move += 1
        seen[state] = move

for grid in grids:
    solve_grid(grid)
