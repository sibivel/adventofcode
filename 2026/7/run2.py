import sys
import copy
from collections import defaultdict
import itertools
inputs = [line.strip() for line in sys.stdin]

coords = {}
rules = defaultdict(set)
# rules from manual investigation:
# inputs.append('FDQRS is -25,82 from VN')
same = {}

for line in inputs:
    words = line.split(' ')
    # print(words)
    if 'is at' in line:
        a = words[0]
        same[a] = a
        coord = tuple(map(int, words[3].split(',')))
        coords[a] = coord
    elif 'from' in line:
        a = words[0]
        same[a] = a
        b = words[4]
        same[b] = b
        dx, dy = map(int, words[2].split(','))
        rules[a].add(('from', (dx, dy), b))
        rules[b].add(('from', (-dx, -dy), a))
    elif 'between' in line:
        a = words[0]
        b = words[3]
        c = words[5]
        same[a] = a
        same[b] = b
        same[c] = c
        rules[a].add(('between', b, c))
        rules[b].add(('double', c, a))
        rules[c].add(('double', b, a))

# reverse_rules = {}


def id(a):
    if same[a] == a:
        return a
    same[a] = id(same[a])
    return same[a]


def normalize_rule(rule):
    if rule[0] == 'from':
        name, delta, a = rule
        return (name, delta, id(a))
    name, b, c = rule
    if name == 'between' and b > c:
        x = b
        b = c
        c = x
    return (name, id(b), id(c))


def merge(a, b):
    a = id(a)
    b = id(b)
    if a == b:
        return a
    if a > b:
        return merge(b, a)
    same[b] = a
    new_rules = set()
    for rule in rules[a]:
        new_rules.add(normalize_rule(rule))
    for rule in rules[b]:
        new_rules.add(normalize_rule(rule))
    rules[a] = new_rules
    if b in coords:
        coords[a] = coords[b]
    return a

# for a in rules:
#     for rule in rules[a]:
#         rule = normalize_rule(rule)
#         if rule in reverse_rules:
#             b = reverse_rules[rule]
#             same[b] = same.get(b, {b})
#             new_set = same[a].union(same[b])
#             for x in new_set:
#                 same[x] = new_set
#         else:
#             reverse_rules[rule] = a
# print(same)

# for a in same:
#     new_rules = []
#     for s in same[a]:
#         new_rules.extend(rules[s])
#     rules[a] = set(new_rules)


# seen = set()


# def resolve_from(rule):
#     _, (dx, dy), b = rule
#     b_coords = resolve(b)
#     if not b_coords:
#         return None
#     bx, by = b_coords
#     return (bx + dx, by + dy)


# def resolve_betweeen(rule):
#     _, b, c = rule
#     b_coords = resolve(b)
#     c_coords = resolve(c)
#     if not b_coords or not c_coords:
#         return None
#     bx, by = b_coords
#     cx, cy = c_coords
#     return ((bx + cx) // 2, (by + cy) // 2)


# def resolve_double(rule):
#     _, b, c = rule
#     b_coords = resolve(b)
#     c_coords = resolve(c)
#     if not b_coords or not c_coords:
#         return None
#     bx, by = b_coords
#     cx, cy = c_coords
#     dx, dy = (cx-bx, cy-by)
#     return (cx+dx, cy+dy)


# def resolve(a):
#     print(len(coords), a, rules[a])
#     if a in coords:
#         return coords[a]
#     for s in same[a]:
#         if s in coords:
#             coords[a] = coords[s]
#             return coords[a]
#     if a in seen:
#         return None
#     seen.add(a)
#     coord = None
#     for rule in rules[a]:
#         if rule[0] == 'from':
#             coord = resolve_from(rule)
#             if coord:
#                 break
#         elif rule[0] == 'between':
#             coord = resolve_betweeen(rule)
#             if coord:
#                 break
#         else:
#             coord = resolve_double(rule)
#             if coord:
#                 break
#     # seen.remove(a)
#     if coord is None:
#         return None
#     coords[a] = coord
#     return coord
# # print(resolve('GBJ'))
# # print(rules['GBJ'])


def solve_from(rule):
    _, (dx, dy), b = rule
    b = id(b)
    if b not in coords:
        return None
    bx, by = coords[b]
    return (bx + dx, by + dy)


def solve_betweeen(rule):
    _, b, c = rule
    b = id(b)
    c = id(c)
    if b not in coords or c not in coords:
        return None
    bx, by = coords[b]
    cx, cy = coords[c]
    return ((bx + cx) // 2, (by + cy) // 2)


def solve_double(rule):
    _, b, c = rule
    b = id(b)
    c = id(c)
    if b not in coords or c not in coords:
        return None
    bx, by = coords[b]
    cx, cy = coords[c]
    dx, dy = (cx-bx, cy-by)
    return (cx+dx, cy+dy)


def solve(rule):
    if rule[0] == 'from':
        return solve_from(rule)
    elif rule[0] == 'between':
        return solve_betweeen(rule)
    elif rule[0] == 'double':
        return solve_double(rule)
    else:
        raise ValueError()


def search(a, seen=set(), pre=''):
    print(pre, 'start', a, id(a), [normalize_rule(r) for r in rules[id(a)]])
    a = id(a)
    if a in coords:
        print(pre, a, 'found', coords[a])
        return True
    if a in seen:
        print(pre, a, 'cycle')
        return False
    seen.add(a)
    for rule in rules[a]:
        solved = True
        for b in rule[1:]:
            if not isinstance(b, tuple):
                solved = solved and b not in seen and search(
                    b, seen, pre + '    ')
        if solved:
            print(pre, a, 'solved', coords[a], rule)
            return True
    print(pre, a, 'not found')
    return False


def track_rules(a, rule, from_rules, between_rules):
    a = id(a)
    if rule[0] == 'from':
        b = id(rule[2])
        from_rules[(a, b)] = rule[1]
    if rule[0] == 'between':
        b = id(rule[1])
        c = id(rule[2])
        between_rules.add((b, a, c))


def add_from_rule(a, b, dx, dy):
    print('rule!', a,b,dx,dy)
    rules[id(a)].add(normalize_rule(('from', (dx, dy), b)))
    rules[id(b)].add(normalize_rule(('from', (-dx, -dy), a)))


def relate_rules(from_rules, between_rules):
    for key, dist in from_rules.items():
        a, b = key
        dx, dy = dist
        for between_rule in between_rules:
            e, f, g = between_rule
            if a == e and b == g:
                add_from_rule(f, b, dx//2, dy//2)
                add_from_rule(f, a, -dx//2, -dy//2)
            elif a == e and b == f:
                add_from_rule(g, a, -2 * dx, -2 * dy)
                add_from_rule(g, b, -dx, -dy)
            elif a == f and b == g:
                add_from_rule(e, a, dx, dy)
                add_from_rule(e, b, 2*dx, 2*dy)
            elif a == f and b == e:
                add_from_rule(e, a, -dx, -dy)
                add_from_rule(e, b, -2*dx, -2*dy)
            elif a == g and b == f:
                add_from_rule(e, a, -2*dx, -2*dy)
                add_from_rule(e, b, -dx, -dy)
            elif a == g and b == e:
                add_from_rule(e, a, -dx/2, -dy/2)
                add_from_rule(e, b, dx//2, dy//2)
    # find parallel and eq lines:
    dist_map = {}
    for key, dist in from_rules.items():
        dist_map[dist] = dist_map.get(dist, [])
        dist_map[dist].append(key)
    
    for dist, lines in dist_map.items():
        for l1, l2 in itertools.permutations(lines, 2):
            if (l1[0], l2[0]) in from_rules:
                dx, dy = from_rules[(l1[0], l2[0])]
                add_from_rule(l1[1], l2[1], dx, dy)
    
# def evaluate_rule(a, rule):
#     if a not in coords:
#         return None
#     c = solve(rule)
#     if not c:
#         return None
#     return c == coords[a]


def run_through():
    while True:
        seen_rules = {}
        from_rules = {}
        between_rules = set()
        source_nodes = [a for a, b in same.items() if a == b]
        curr = (len(coords), len(source_nodes), len(same))
        print(curr)
        for a in source_nodes:
            for rule in rules[a]:
                rule = normalize_rule(rule)
                if rule in seen_rules:
                    merge(a, seen_rules[rule])
                coord = solve(rule)
                if coord:
                    nodes_with_same_coord = set(
                        id(b) for b, c in coords.items() if c == coord)
                    for b in nodes_with_same_coord:
                        a = merge(a, b)
                    coords[a] = coord
                seen_rules[rule] = a
                track_rules(a, rule, from_rules, between_rules)
        # relate from and between rules to make more rules
        relate_rules(from_rules, between_rules)
        if curr == (len(coords), len(source_nodes), len(same)):
            break


run_through()
# print(coords[id('X')])
search('X')
print(id('X') in coords)
# solutions = []
# old = (copy.deepcopy(rules), copy.deepcopy(same), copy.deepcopy(coords))
# for x in range(-1000, 1000):
#     for y in range(-1000, 1000):
#         coords[id('X')] = (x,y)
#         if run_through():
#             print(x, y)
#             solutions.append((x,y))
#         rules, same, coords = old

# print(coords['GBJ'])
