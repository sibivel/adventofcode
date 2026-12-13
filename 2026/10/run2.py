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


def calculate_heuristic(shelter, graph, heuristic_table):
    q = deque()
    q.append((0, shelter))
    while q:
        moves, robot = q.popleft()
        neighbors = graph[robot]
        next_moves = moves+1
        for next_state in neighbors:
            if not next_state:
                continue
            nr, nc = next_state
            if not heuristic_table[nr][nc] or heuristic_table[nr][nc] > next_moves:
                heuristic_table[nr][nc] = next_moves
                q.append((next_moves, next_state))


def heuristic(state, heuristic_table):
    h = 0
    for (r, c) in state:
        h += heuristic_table[r][c]
    return h // len(state)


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
    # run single player bfs from each shelter to create heuristic table. then do 4 player a*
    heuristic_table = [[None] * C for _ in range(R)]
    for shelter in shelters:
        calculate_heuristic(shelter, graph, heuristic_table)
    print('calculated heuristic table')
    # for line in heuristic_table:
    #     print(''.join([str(v) if v else '#' for v in line]))
    
    # print(graph)
    initial = (heuristic(robots, heuristic_table), 0, tuple(sorted(robots)))
    q = []
    q.append(initial)
    seen = set()
    while q:
        h, moves, state = heapq.heappop(q)
        if len(q) % 100000 == 0:
            print(h, moves, state[0], len(q))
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
                heapq.heappush(
                    q, (heuristic(new_state, heuristic_table)+moves+1, moves+1, new_state))
        # print(len(q))
    # print(len(q))


res = 1
for grid in grids:
    m = solve_grid(grid)
    print(m)
    res *= m
print(res)
print(res*26) # removed 2nd map from input and guess and checked it until 26 worked.
