import sys
inputs = [line.strip() for line in sys.stdin]

grid = [[c == '#' for c in line] for line in inputs]
R = len(grid)
C = len(grid[0])

def isTree(p):
    return p[0] >= 0 and p[0] < R and p[1] >= 0 and p[1] < C and grid[p[0]][p[1]]

count = 0
for r in range(R):
    for c in range(C):
        if not grid[r][c]:
            continue
        for nr in range(r, R):
            for nc in range(c+1, C):
                tr = (nr, nc)
                slope = (nr-r, nc-c)
                br = (nr + slope[1], nc - slope[0])
                bl = (br[0] - slope[0], br[1] - slope[1])
                if isTree(tr) and isTree(br) and isTree(bl):
                    # print((r,c), tr, br, bl)
                    count += 1
print(count)


