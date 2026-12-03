import sys
import collections
inputs = [line.strip() for line in sys.stdin]

colors = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5
}
for input in inputs:
    cur = 0
    dist = 0
    input = [colors[c] for c in input]
    counter = collections.Counter(input)
    while counter.total() > 0:
        if counter[cur] > 0:
            dist += 6
            counter[cur] -= 1
            continue
        for i in range(5, 0, -1):
            n = (cur + i) % 6
            if counter[n] > 0:
                dist += i
                counter[n] -= 1
                cur = n
                break
    print(dist)
    
    
