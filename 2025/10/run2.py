import sys
from scipy.optimize import linprog


def findFewestPresses(neededJoltages, buttons):
    N = len(buttons)  # number of buttons
    J = len(neededJoltages)
    # try to find vector x, which is [Nx1] and represents the number of each button presses.
    c = [1] * N  # cT * x = total button presses
    # [J x N] each row represents the buttons that would light up that indicator.
    A_eq = [[1 if i in b else 0 for b in buttons] for i in range(J)]
    b_eq = list(neededJoltages)  # [Jx1]
    res = linprog(c, A_eq=A_eq, b_eq=b_eq, bounds=(0, None), integrality=1)
    print(res.fun, res.x) # res.x is x. res.fun = cT * x which is the sum of all the presses.
    return round(res.fun)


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
    print(pushes)
    count += pushes

print(count)
