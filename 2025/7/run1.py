import sys

inputs = [list(line.strip()) for line in sys.stdin]
R = len(inputs)
C = len(inputs[0])

count = 0
print(R,C)
for r in range(1, R):
    for c in range(C):
        above = inputs[r-1][c]
        if above in ('|', 'S'):
            if inputs[r][c] == '.':
                inputs[r][c] = '|'
            elif inputs[r][c] == '^':
                count += 1
                if c > 0:
                    inputs[r][c-1] = '|'
                if c < R-1:
                    inputs[r][c+1] = '|'

print(count)
