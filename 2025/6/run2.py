import sys

inputs = [list(line.replace('\n','')) for line in sys.stdin]
print(inputs)
R = len(inputs)
C = len(inputs[0])

numbers = [''.join([inputs[r][c] for r in range(R)]).replace(' ','') for c in range(C)]
print(numbers)
count = 0
a = 0
for s in numbers:
    if not s:
        continue
    elif s[-1] == '*':
        count += a
        print(a)
        op = '*'
        a = int(s[:-1])
    elif s[-1] == '+':
        count += a
        print(a)
        op = '+'
        a = int(s[:-1])
    elif op == '+':
        a += int(s)
    else:
        a *= int(s)

print(count + a)
