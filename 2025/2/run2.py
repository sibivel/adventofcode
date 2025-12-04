import sys

def isInvalid(x):
    s = str(x)
    n = len(s)
    h = n//2
    for l in range(1, h+1):
        # print(s, l, [s[i:i+l] for i in range(0, n, l)])
        if len(set([s[i:i+l] for i in range(0, n, l)])) == 1:
            return True
    return False

inputs = [line.strip() for line in sys.stdin]
count = 0
for r in inputs[0].split(','):
    print(count)
    [l, r] = r.split('-')
    l = int(l)
    r = int(r)
    for x in range(l, r+1):
        if isInvalid(x):
            count+=x
print(count)
    
    
