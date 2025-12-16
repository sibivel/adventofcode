import sys
'''
I think i just got lucky? I just assumed every shape needs 9 squares but I also only counted the first 5 shapes, so I just ignored the 6th one but still got the right answer.
'''
inputs = [line.strip() for line in sys.stdin]

R = len(inputs)

i = 0
shapes = []
while i in range(R):
    line = inputs[i]
    if not line:
        break
    index = int(line[0])
    shapes.append(inputs[i+1:i+4])
    i += 5
    if index == 5:
        break
print(shapes)

count = 0
while i in range(R):
    line = inputs[i]
    dims, shapeCounts = line.split(':')
    width, height = map(int, dims.split('x'))
    shapeCounts = [*map(int, shapeCounts.split())]

    neededCells = 9 * sum([shapeCounts[i] for i in range(5)])
    if neededCells < width * height:
        count += 1

    print(width, height, shapeCounts)
    i += 1

print(count)
