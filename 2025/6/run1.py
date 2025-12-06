import sys

inputs = [line.strip().split() for line in sys.stdin]
print(inputs)
R = len(inputs)
C = len(inputs[0])

count = 0
print(R,C)
for c in range(C):
    op = inputs[-1][c]
    a = int(inputs[0][c])
    for r in range(1, R-1):
        if op == '+':
            a += int(inputs[r][c])
        else:
            a *= int(inputs[r][c])
    print(a)
    count += a

print(count)
