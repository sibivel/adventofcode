import sys
inputs = [line.strip() for line in sys.stdin]

grid = [[c == '#' for c in line] for line in inputs]
R = len(grid)
C = len(grid[0])

count = 0
for r in range(R):
    for c in range(C):
        if not grid[r][c]:
            continue
        nr = r + 1
        nc = c + 1
        while nr < R and nc < C:
            if grid[nr][nc] and grid[r][nc] and grid[nr][c]:
                count += 1
            nr += 1
            nc += 1
print(count)