import sys
from collections import defaultdict
import itertools
inputs = [line.strip() for line in sys.stdin]

connections = defaultdict(set)
for line in inputs:
    a, bs = line.split('-')
    bs = bs.split(',')
    a = int(a)
    for b in bs:
        b = int(b)
        connections[a].add(b)
        connections[b].add(a)

constraints = {
    1: (47, 30),
    2: (29, 59),
    3: (56, 35),
}

dirs = [(0, 1), (0, -1), (1, 0), (-1, 0)]


def get_coordinate(neighbors, coords, used_coords):
    neighbors = [n for n in neighbors if n in coords]
    if not neighbors:
        return None
    options = None
    for n in neighbors:
        n_options = [(coords[n][0]+d[0], coords[n][1]+d[1]) for d in dirs]
        n_options = [o for o in n_options if o not in used_coords]
        if options is None:
            options = n_options
        else:
            options = set(n_options).intersection(options)
    if len(options) == 1:
        return list(options)[0]
    return None
        


def search(coords):
    used_coords = set(coords.values())
    done = False
    while not done:
        done = True
        for p in connections:
            if p in coords:
                continue
            neighbors = connections[p]
            coord = get_coordinate(neighbors, coords, used_coords)
            if coord:
                if p in constraints and constraints[p] != coord:
                    return None
                coords[p] = coord
                used_coords.add(coord)
                done = False
    if len(used_coords) == len(connections):
        return coords
    return None
    


one_neighbors = connections[1]
for dir_perm in itertools.permutations(dirs, len(one_neighbors)):
    coords = {
        1: constraints[1]
    }
    valid = True
    for i, neighbor in enumerate(one_neighbors):
        coords[neighbor] = (coords[1][0] + dir_perm[i][0],
                            coords[1][1] + dir_perm[i][1])
        if neighbor in constraints and coords[neighbor] != constraints[neighbor]:
            valid = False
            break
    if not valid:
        continue
    coords = search(coords)
    if coords:
        # print(coords)
        for p in [1,2,3,2026]:
            print(p, coords[p])
