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

ranges.sort()
print(ranges)

i = 0
while i < len(ranges) - 1:
    if ranges[i][1] >= ranges[i+1][0]:
        ranges[i] = [ranges[i][0], max(ranges[i][1], ranges[i+1][1])]
        del ranges[i+1]
    else:
        i += 1

for r in ranges:
    count += r[1] - r[0] + 1

print(ranges)
print(count)