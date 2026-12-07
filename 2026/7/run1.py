import sys
from collections import defaultdict
inputs = [line.strip() for line in sys.stdin]

coords = {}
rules = defaultdict(list)

for line in inputs:
    words = line.split(' ')
    print(words)
    if 'is at' in line:   
        a = words[0]
        coord = tuple(map(int, words[3].split(',')))
        coords[a] = coord 
    elif 'from' in line:
        a = words[0]
        b = words[4]
        coord = tuple(map(int, words[2].split(',')))
        rules[a].append(('from', coord, b))
    elif 'between' in line:
        a = words[0]
        b = words[3]
        c = words[5]
        rules[a].append(('between', b, c))                    


def resolve_from(rule):
    _, (dx, dy), b = rule
    bx, by = resolve(b)
    return (bx + dx, by + dy)

def resolve_betweeen(rule):
    _, b, c = rule
    bx, by = resolve(b)
    cx, cy = resolve(c)
    return ((bx + cx) // 2, (by + cy) // 2)
    
 

def resolve(a):
    if a in coords:
        return coords[a]
    rule = rules[a][0]
    if rule[0] == 'from':
        coords[a] = resolve_from(rule)
        return coords[a]
    else:
        coords[a] = resolve_betweeen(rule)
        return coords[a]
    
print(resolve('SHOVEL'))

