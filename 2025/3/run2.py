import sys

inputs = [line.strip() for line in sys.stdin]
count = 0
for line in inputs:
    q = ""
    m = 0
    for c in line:
        q += c
        if len(q) == 13:
            i = 0
            while i < 12 and q[i] >= q[i+1]:
                i += 1
            # print(q, q[:i], q[i], q[i+1:])
            q = q[:i] + q[i+1:]
        # print(q)
        m = max(m, int(q))
    print(m)
    count += m
            
print(count)
    
    
