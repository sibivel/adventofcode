import sys
import math


def getSet(sets, a):
    if sets[a] != a:
        sets[a] = getSet(sets, sets[a])
    return sets[a]


def union(sets, size, a, b):
    a = getSet(sets, a)
    b = getSet(sets, b)
    if size[a] < size[b]:
        return union(sets, size, b, a)
    if a == b:
        return
    sets[b] = a
    size[a] += size[b]


inputs = [line.strip() for line in sys.stdin]

R = len(inputs)

count = 0
coords = []
for line in inputs:
    coords.append(tuple(int(v) for v in line.split(',')))
# print(coords)

pairs = []
for i in range(R):
    for j in range(i+1, R):
        pairs.append((math.dist(coords[i], coords[j]), i, j))
pairs.sort()
# print(pairs)

sets = [i for i in range(R)]
size = [1 for _ in range(R)]

for (_, a, b) in pairs:
    union(sets, size, a, b)
    if size[sets[a]] == R:
        print(coords[a], coords[b], coords[a][0] * coords[b][0])
        break
