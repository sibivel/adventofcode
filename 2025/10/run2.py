import sys
from collections import deque
import math

def findFewestPresses(neededJoltages, buttons):
    start = [0] * len(neededJoltages)
    visited = {','.join(map(str,start)): 0}
    q = deque([(start, 0)])

    while q:
        joltages, steps = q.popleft()
        # diff = [neededJoltages[i] - joltages[i] for i in range(len(joltages))]
        # gcd = math.gcd(diff)
        # inverse = [d // gcd for d in diff]
        # inverseString
        # print(len(q), joltages, steps)
        for button in buttons:
            newJoltages = list(joltages)
            for l in button:
                newJoltages[l] += 1
            newJoltages = tuple(newJoltages)
            if newJoltages not in visited:
                greater = False
                equal = True
                for i in range(len(neededJoltages)):
                    if newJoltages[i] > neededJoltages[i]:
                        greater = True
                    if newJoltages[i] < neededJoltages[i]:
                        equal = False
                if greater:
                    continue
                if equal:
                    return steps+1
                visited[newJoltages] = steps+1
                q.append((newJoltages, steps+1))
                print(newJoltages)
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
    pushes = findFewestPresses(joltages, buttons)
    print(lightString, buttons, pushes)
    count += pushes

print(count)
