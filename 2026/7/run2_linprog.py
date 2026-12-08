import sys
from scipy.optimize import linprog
import numpy as np
inputs = [line.strip() for line in sys.stdin]

id_increment = 0
ids = {}
def id(a):
    global id_increment
    if a not in ids:
        ids[a] = id_increment
        id_increment += 1
    return ids[a]

# Aeq * X = Beq where X is a Nx1 vector where N is # of points.
# Aeq is M x N and each row is the coefficients in the equation. Beq is Mx1 and the constants in the equation.
coefficients = [] # will convert it to vectors later
Beq = []

for line in inputs:
    words = line.split(' ')
    if 'is at' in line:
        a = id(words[0])
        point = tuple(map(int, words[3].split(',')))
        coefficients.append([(a, 1)])
        Beq.append(point[0])
        Beq.append(point[1])
    elif 'from' in line:
        a = id(words[0])
        b = id(words[4])
        delta = tuple(map(int, words[2].split(',')))
        coefficients.append([(b, 1), (a,-1)])
        Beq.append(delta[0])
        Beq.append(delta[1])
    elif 'between' in line:
        a = id(words[0])
        b = id(words[3])
        c = id(words[5])
        coefficients.append([(a, -2), (b, 1), (c, 1)])
        Beq.append(0)
        Beq.append(0)
        
N = id_increment
M = len(Beq)

Aeq = np.zeros((M,N*2))
for row in range(M//2):
    coes = coefficients[row]
    for i, c in coes:
        Aeq[2*row][2*i] = c
        Aeq[2*row+1][2*i+1] = c

c = np.zeros((2*N,))
c[2 * id('X')] = 1
c[2 * id('X')+1] = 1
# solve Xs:
res = linprog(c, A_eq=Aeq, b_eq=Beq, bounds=(-1000, 1000))
print(res)
# print(resX[id('X')])

