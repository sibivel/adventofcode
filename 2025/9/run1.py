import sys

def area(a, b):
    ax, ay = a
    bx, by = b
    return (abs(ax-bx)+1) * (abs(ay-by)+1)

inputs = [line.strip() for line in sys.stdin]

R = len(inputs)

count = 0
coords = []
for line in inputs:
    coords.append(tuple(int(v) for v in line.split(',')))

pairs = []
for i in range(R):
    for j in range(i+1, R):
        pairs.append((area(coords[i], coords[j]), i, j))

print(max(pairs))