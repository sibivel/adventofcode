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
connections = int(sys.argv[1])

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

for i in range(connections):
    (_, a, b) = pairs[i]
    union(sets, size, a, b)

distinctSizes = [size[a] for a in range(R) if a == sets[a]]
distinctSizes.sort(reverse=True)
print(distinctSizes)
print(math.prod(distinctSizes[:3]))
