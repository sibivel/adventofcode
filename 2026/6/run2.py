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

constraints = {
    1: (11, 20),
    2: (10, 22),
    3: (12, 20),
}

dirs = [(0,1), (0,-1), (1,0), (-1,0)]

center = 513


        

