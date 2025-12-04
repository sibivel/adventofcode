import sys

inputs = [line.strip() for line in sys.stdin]
count = 0
for line in inputs:
    maxSeen = 0
    m = 0
    for c in line:
        x = int(c)
        v = 10 * maxSeen + x
        m = max(m, v)
        maxSeen = max(maxSeen, x)
    count += m
            
print(count)
    
    
