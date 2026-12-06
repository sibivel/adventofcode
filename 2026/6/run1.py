import sys
from collections import defaultdict
inputs = [line.strip() for line in sys.stdin]

connections = defaultdict(set)
for line in inputs:
    a, bs = line.split('-')
    bs = bs.split(',')
    for b in bs:
        connections[a].add(b)
        connections[b].add(a)


def find_nexts(connections):
    m = 10
    cs = []
    for c in connections:
        n = len(connections[c])
        if n < m:
            m = n
            cs = [c]
        elif n == m:
            cs.append(c)
    return cs

def find_center(connections):
    cs = find_nexts(connections)
    while cs:
        print(cs)
        for c in cs:
            for d in list(connections[c]):
                connections[d].remove(c)
            connections.pop(c)
        cs = find_nexts(connections)

find_center(connections)