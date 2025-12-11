import sys
from collections import deque


def findFewestPresses(neededLights, buttons):
    start = '.' * len(neededLights)
    visited = {start: 0}
    q = deque([(start, 0)])

    while q:
        lights, steps = q.popleft()
        for button in buttons:
            newLightList = list(lights)
            for l in button:
                newLightList[l] = '#' if lights[l] == '.' else '.'
            newLights = ''.join(newLightList)
            if newLights == neededLights:
                return steps+1
            if newLights not in visited:
                visited[newLights] = steps+1
                q.append((newLights, steps+1))
    return -1


inputs = [line.strip() for line in sys.stdin]

R = len(inputs)
count = 0
for line in inputs:
    endOfLights = line.find(']')
    lightString = line[1:endOfLights]
    startOfVoltage = line.find('{')

    buttons = []
    buttonString = line[endOfLights+2:startOfVoltage-1]
    for s in buttonString.split():
        s = s[1:-1]
        button = [int(d) for d in s.split(',')]
        buttons.append(button)
    pushes = findFewestPresses(lightString, buttons)
    print(lightString, buttons, pushes)
    count += pushes

print(count)
