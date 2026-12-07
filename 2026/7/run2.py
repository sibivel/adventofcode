import sys
import random
from collections import defaultdict
inputs = [line.strip() for line in sys.stdin]

coords = {}
rules = defaultdict(list)
for line in inputs:
    words = line.split(' ')
    # print(words)
    if 'is at' in line:
        a = words[0]
        coord = tuple(map(int, words[3].split(',')))
        coords[a] = coord
    elif 'from' in line:
        a = words[0]
        b = words[4]
        dx, dy = map(int, words[2].split(','))
        rules[a].append(('from', (dx, dy), b))
        rules[b].append(('from', (-dx, -dy), a))
    elif 'between' in line:
        a = words[0]
        b = words[3]
        c = words[5]
        rules[a].append(('between', b, c))
        rules[b].append(('double', c, a))
        rules[c].append(('double', b, a))

reverse_rules = {}
same = {}
for a in rules:
    same[a] = same.get(a, {a})
    for rule in rules[a]:
        if rule in reverse_rules:
            b = reverse_rules[rule]
            same[b] = same.get(b, {b})
            new_set = same[a].union(same[b])
            for x in new_set:
                same[x] = new_set
        else:
            reverse_rules[rule] = a
print(same)

for a in same:
    new_rules = []
    for s in same[a]:
        new_rules.extend(rules[s])
    rules[a] = set(new_rules)

seen = set()


def resolve_from(rule):
    _, (dx, dy), b = rule
    b_coords = resolve(b)
    if not b_coords:
        return None
    bx, by = b_coords
    return (bx + dx, by + dy)


def resolve_betweeen(rule):
    _, b, c = rule
    b_coords = resolve(b)
    c_coords = resolve(c)
    if not b_coords or not c_coords:
        return None
    bx, by = b_coords
    cx, cy = c_coords
    return ((bx + cx) // 2, (by + cy) // 2)


def resolve_double(rule):
    _, b, c = rule
    b_coords = resolve(b)
    c_coords = resolve(c)
    if not b_coords or not c_coords:
        return None
    bx, by = b_coords
    cx, cy = c_coords
    dx, dy = (cx-bx, cy-by)
    return (cx+dx, cy+dy)


def resolve(a):
    print(len(coords), a, rules[a])
    if a in coords:
        return coords[a]
    for s in same[a]:
        if s in coords:
            coords[a] = coords[s]
            return coords[a]
    if a in seen:
        return None
    seen.add(a)
    coord = None
    for rule in rules[a]:
        if rule[0] == 'from':
            coord = resolve_from(rule)
            if coord:
                break
        elif rule[0] == 'between':
            coord = resolve_betweeen(rule)
            if coord:
                break
        else:
            coord = resolve_double(rule)
            if coord:
                break
    # seen.remove(a)
    if coord is None:
        return None
    coords[a] = coord
    return coord
# print(resolve('GBJ'))
# print(rules['GBJ'])


def solve_from(rule):
    _, (dx, dy), b = rule
    if b not in coords:
        return None
    bx, by = coords[b]
    return (bx + dx, by + dy)


def solve_betweeen(rule):
    _, b, c = rule
    if b not in coords or c not in coords:
        return None
    bx, by = coords[b]
    cx, cy = coords[c]
    return ((bx + cx) // 2, (by + cy) // 2)


def solve_double(rule):
    _, b, c = rule
    if b not in coords or c not in coords:
        return None
    bx, by = coords[b]
    cx, cy = coords[c]
    dx, dy = (cx-bx, cy-by)
    return (cx+dx, cy+dy)


while 'X' not in coords:
    print(len(coords.keys()))
    curr_length = len(coords)
    for a in rules:
        if a in coords:
            continue
        for rule in rules[a]:
            if rule[0] == 'from':
                coord = solve_from(rule)
            elif rule[0] == 'between':
                coord = solve_betweeen(rule)
            else:
                coord = solve_double(rule)
            if coord:
                for b, c in coords.items():
                    if c == coord:
                        same[a].add(b)
                        rules[a] = set(list(rules[a]) + list(rules[b]))
                for s in same[a]:
                    coords[s] = coord
                    same[s] = same[a]
                    rules[s] = rules[a]
    if len(coords) == curr_length:
        break

q = ['X']
seen = set()
while q:
    print(q)
    nq = []
    for a in q:
        for rule in rules[a]:
            for b in rule[1:]:
                if not isinstance(b, tuple) and b not in seen and b not in coords:
                    nq.append(b)
    q = set(nq)
    seen.update(nq)

            
    
