import sys


def area(a, b):
    ax, ay = a
    bx, by = b
    return (abs(ax-bx)+1) * (abs(ay-by)+1)


def isValidRect(a, b, coords):
    ax, ay = a
    bx, by = b
    lx = min(ax, bx)
    rx = max(ax, bx)
    ly = min(ay, by)
    ry = max(ay, by)

    for (x, y) in coords:
        if x > lx and x < rx and y > ly and y < ry:
            return False
    return True


def getLine(a, b):
    ax, ay = a
    bx, by = b
    lx = min(ax, bx)
    rx = max(ax, bx)
    ly = min(ay, by)
    ry = max(ay, by)
    if ax == bx:
        return [(ax, y) for y in range(ly+1, ry)]
    else:
        return [(x, ay) for x in range(lx+1, rx)]


inputs = [line.strip() for line in sys.stdin]

R = len(inputs)

count = 0
coords = []
linePoints = set()
for line in inputs:
    coords.append(tuple(int(v) for v in line.split(',')))
    linePoints.add(coords[-1])
    if len(coords) == 1:
        continue
    for point in getLine(coords[-2], coords[-1]):
        if point in linePoints:
            print(line, point, coords)
        linePoints.add(point)
for point in getLine(coords[-1], coords[0]):
    if point in linePoints:
        print(line, point, coords)
    linePoints.add(point)
print(f'line points {len(linePoints)}')
pairs = []
for i in range(R):
    for j in range(i+1, R):
        if isValidRect(coords[i], coords[j], linePoints):
            pairs.append((area(coords[i], coords[j]), i, j))
print(linePoints)
print(max(pairs))
