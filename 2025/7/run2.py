import sys

inputs = [list(line.strip()) for line in sys.stdin]

R = len(inputs)
C = len(inputs[0])
for r in range(R):
    for c in range(C):
        if inputs[r][c] == '.':
            inputs[r][c] = 0
            
count = 0
print(R,C)
for r in range(1, R):
    for c in range(C):
        above = inputs[r-1][c]
        if above == 'S':
            inputs[r][c] = 1
        elif above != '^':
            if inputs[r][c] == '^':
                if c > 0:
                    inputs[r][c-1] = inputs[r][c-1] + inputs[r-1][c]
                if c < C-1:
                    inputs[r][c+1] = inputs[r][c+1] + inputs[r-1][c]
            else:
                inputs[r][c] += above

print(sum(inputs[R-1]))
