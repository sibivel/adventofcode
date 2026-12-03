import sys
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
    for c in input:
        n = colors[c]
        if n > cur:
            dist += n-cur
        else:
            dist += 6 + n - cur
        cur = n
    print(dist)
    
    
