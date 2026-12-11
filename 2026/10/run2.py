import sys
import heapq
from collections import deque
inputs = [line.strip() for line in sys.stdin]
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

def heuristic(robots, shelters):
    h = 0
    for r,c in robots:
        d = 1000
        for sr, sc in shelters:
            d = min(d, abs(sr-r) + abs(sc-c))
        h += d
    return h // len(robots)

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
    # print(graph)
    initial = (heuristic(robots, shelters), 0, tuple(sorted(robots)))
    q = []
    q.append(initial)
    seen = set()
    while q:
        _, moves, state = heapq.heappop(q)
        # print(moves, state, len(q))
        if state in seen:
            continue
        if len([robot for robot in state if robot not in shelters]) == 0:
            return moves
        seen.add(state)
        # print(seen)
        for d in range(4):
            new_robots = set()
            for robot in state:
                if graph[robot][d]:
                    new_robots.add(graph[robot][d])
                else:
                    new_robots.add(robot)
            new_state = tuple(sorted(new_robots))
            if new_state not in seen:
                heapq.heappush(q, (heuristic(new_state, shelters)+moves+1, moves+1, new_state))
        # print(len(q))
    # print(len(q))

res = 1
for grid in grids:
    m = solve_grid(grid)
    print(m)
    res *= m
print(res)