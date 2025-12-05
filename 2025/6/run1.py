import sys

inputs = [line.strip() for line in sys.stdin]

R = len(inputs)

count = 0

ranges = []
i = 0
while i < R:
    line = inputs[i]
    if not line:
        break
    r = [int(v) for v in line.split('-')]
    ranges.append(r)
    i += 1
i += 1
print(ranges)

while i < R:
    num = int(inputs[i])
    for r in ranges:
        if num >= r[0] and num <= r[1]:
            count += 1
            break
    print(count, num)
    i += 1

print(count)
