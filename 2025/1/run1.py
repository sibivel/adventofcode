import sys

inputs = [line.strip() for line in sys.stdin]
count = 0
v = 50
for line in inputs:
    num = int(line[1:])
    if line[0] == 'L':
        v -= num
    else:
        v += num
    
    v += 100
    v %= 100
    if v == 0:
        count += 1
print(count)
    
    
