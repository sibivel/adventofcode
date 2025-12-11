import sys
from collections import deque


def findFewestPresses(needed, buttons, current, index):
    if needed == current:
        return 0
    if index == len(buttons):
        return -1
    button = buttons[index]
    # print(current, button)
    
    r = sys.maxsize
    pushes = 0
    done = False
    while not done:
        steps = findFewestPresses(needed, buttons, current.copy(), index+1)
        if steps >= 0:
            r = min(r, pushes + steps)
        for i in button:
            current[i] += 1
            if current[i] > needed[i]:
                done = True
        pushes += 1
    if r < sys.maxsize:
        print(r, needed, current)
        return r
    return -1


inputs = [line.strip() for line in sys.stdin]

R = len(inputs)
count = 0
for line in inputs:
    endOfLights = line.find(']')
    lightString = line[1:endOfLights]
    startOfJoltage = line.find('{')
    joltageString = line[startOfJoltage+1:-1]
    joltages = [int(j) for j in joltageString.split(',')]
    
    buttons = []
    buttonString = line[endOfLights+2:startOfJoltage-1]
    for s in buttonString.split():
        s = s[1:-1]
        button = [int(d) for d in s.split(',')]
        buttons.append(button)
    pushes = findFewestPresses(joltages, buttons, [0] * len(joltages), 0)
    print(lightString, buttons, pushes, joltages)
    count += pushes

print(count)
