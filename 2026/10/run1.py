import sys
import heapq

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


def solve_grid(grid):
    R = len(grid)
    C = len(grid[0])
    for line in grid:
        print(line)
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
                    continue
                np = (nr, nc)
                neighbors.append(np)
            graph[p] = neighbors
    # print(graph)
    initial = (len(robots), 0, tuple(sorted(robots)))
    q = []
    q.append(initial)
    seen = set()
    while q:
        num_robots, moves, state = heapq.heappop(q)
        # print(moves, state, len(q))
        if state in seen:
            continue
        if len(state) == 0:
            return moves
        seen.add(state)
        # print(seen)
        for robot in state:
            # print(robot, graph[robot])
            new_robots = set([robo for robo in state if robo != robot])
            for option in graph[robot]:
                if option in new_robots:
                    continue
                if option not in shelters:
                    new_robots.add(option)
                new_state = tuple(sorted(new_robots))
                if new_state not in seen:
                    heapq.heappush(q, (len(new_state), moves+1, new_state))
                if option in new_robots:
                    new_robots.remove(option)
        # print(len(q))
    # print(len(q))

res = 1
for grid in grids:
    m = solve_grid(grid)
    print(m)
    res *= m
print(res)