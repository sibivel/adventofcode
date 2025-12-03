import sys

inputs = [line.strip() for line in sys.stdin]
count = 0
v = 50
for line in inputs:
    num = int(line[1:])
    if line[0] == 'L':
        base = num - v
        if base >= 0:
            count += base // 100 + 1
            if v == 0:
                count -= 1
        v -= num
        # if v < 0:
        #     count += 1
    else:
        base = num + v
        count += base // 100
        v = base
        if v == 0:
            count += 1
    v += 100
    v %= 100
    print(line, v, count)
print(count)
    
    
