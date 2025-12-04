import sys

def isInValid(x):
    s = str(x)
    n = len(s)
    if n % 2 == 1:
        return False
    return s[0:n//2] == s[n//2:n]

inputs = [line.strip() for line in sys.stdin]
count = 0
for r in inputs[0].split(','):
    [l, r] = r.split('-')
    l = int(l)
    r = int(r)
    for x in range(l, r+1):
        if isInValid(x):
            count+=x
print(count)
    
    
