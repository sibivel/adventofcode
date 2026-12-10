import sys
inputs = [line.strip() for line in sys.stdin]
sys.setrecursionlimit(1000000)
R = len(inputs)
C = len(inputs[0])

grid = [[c for c in line] for line in inputs]


def get_neighbors(r, c):
    up, down, left, right = ('#', '#', '#', '#')
    if r-1 >= 0:
        up = grid[r-1][c]
    if r+1 < R:
        down = grid[r+1][c]
    if c-1 >= 0:
        left = grid[r][c-1]
    if c+1 < C:
        right = grid[r][c+1]
    return (up, down, left, right)


def deduce_char(neighbors):
    up, down, left, right = neighbors
    up_port = up in ('|', 'F', '7')
    down_port = down in ('|', 'L', 'J')
    left_port = left in ('-', 'F', 'L')
    right_port = right in ('-', '7', 'J')

    must_connect = len(
        [n for n in [up_port, down_port, left_port, right_port] if n])
    if must_connect > 2:
        raise ValueError(grid, neighbors)
    if must_connect == 2:
        return available_to_chars((up_port, down_port, left_port, right_port))[0]
    up_available = up_port or up == '.'
    down_available = down_port or down == '.'
    left_available = left_port or left == '.'
    right_available = right_port or right == '.'
    available = len([n for n in [up_available, down_available,
                    left_available, right_available] if n])
    if available == 2:
        return available_to_chars((up_available, down_available, left_available, right_available))[0]
    return '.'


def get_possible_chars(neighbors):
    up, down, left, right = neighbors
    up_available = up in ('|', 'F', '7', '.')
    down_available = down in ('|', 'L', 'J', '.')
    left_available = left in ('-', 'F', 'L', '.')
    right_available = right in ('-', '7', 'J', '.')
    return available_to_chars((up_available, down_available, left_available, right_available))


def get_possible_chars2(neighbors):
    up, down, left, right = neighbors
    up_available = up in ('|', 'F', '7')
    down_available = down in ('|', 'L', 'J')
    left_available = left in ('-', 'F', 'L')
    right_available = right in ('-', '7', 'J')

    up_dot = up == '.'
    down_dot = down == '.'
    left_dot = left == '.'
    right_dot = right == '.'
    return available_to_chars2((up_available, down_available, left_available, right_available), (up_dot, down_dot, left_dot, right_dot))


def available_to_chars(neighbor_availability):
    up, down, left, right = neighbor_availability
    l = []
    if up and down:
        l.append('|')
    if left and right:
        l.append('-')
    if right and down:
        l.append('F')
    if left and down:
        l.append('7')
    if up and right:
        l.append('L')
    if left and up:
        l.append('J')
    return l


def available_to_chars2(neighbor_availability, neighbor_dots):
    up, down, left, right = neighbor_availability
    up_dot, down_dot, left_dot, right_dot = neighbor_dots
    l = []
    if (up or up_dot) and (down or down_dot) and not left and not right:
        l.append('|')
    if (left or left_dot) and (right or right_dot) and not up and not down:
        l.append('-')
    if (right or right_dot) and (down or down_dot) and not left and not up:
        l.append('F')
    if (left or left_dot) and (down or down_dot) and not up and not right:
        l.append('7')
    if (up or up_dot) and (right or right_dot) and not left and not down:
        l.append('L')
    if (left or left_dot) and (up or up_dot) and not right and not down:
        l.append('J')
    return l


def populate():
    added = 0
    for r in range(R):
        for c in range(C):
            char = grid[r][c]
            if char != '.':
                continue
            neighbors = get_neighbors(r, c)
            grid[r][c] = deduce_char(neighbors)
            if grid[r][c] != '.':
                added += 1
    return added


def get_connections(r, c):
    conns = []
    char = grid[r][c]
    up, down, left, right = get_neighbors(r, c)
    if up in ('|', 'F', '7') and char in ('|', 'L', 'J'):
        conns.append((r-1, c))
    if down in ('|', 'L', 'J') and char in ('|', 'F', '7'):
        conns.append((r+1, c))
    if left in ('-', 'F', 'L') and char in ('-', '7', 'J'):
        conns.append((r, c-1))
    if right in ('-', '7', 'J') and char in ('-', 'F', 'L'):
        conns.append((r, c+1))
    return conns


non_walls = []


def next_nodes(r, c, char):
    if char == '|':
        return [(r-1, c), (r+1, c)]
    if char == '-':
        return [(r, c-1), (r, c+1)]
    if char == 'F':
        return [(r+1, c), (r, c+1)]
    if char == '7':
        return [(r+1, c), (r, c-1)]
    if char == 'L':
        return [(r-1, c), (r, c+1)]
    if char == 'J':
        return [(r-1, c), (r, c-1)]

def populate2(node, prev, seen):
    if len(seen) % 100 == 0:
        print(len(seen))
    if node in seen:
        return len(seen) == NON_WALL_COUNT
    seen.add(node)
    r,c = node
    chars = [grid[r][c]]
    if grid[r][c] == '.':
        chars = get_possible_chars2(get_neighbors(r, c))
    old = grid[r][c]
    for char in chars:
        grid[r][c] = char
        nexts = next_nodes(r, c, char)
        if prev and prev not in nexts:
            continue
        nex = [n for n in nexts if n != prev][0]
        if populate2(nex, node, seen):
            return True
    grid[r][c] = old
    seen.remove(node)
    return False


def print_grid():
    print()
    for line in grid:
        print(''.join(line))


CHAR_TO_TIME = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13,
}


def to_print_time():
    time = 0
    for r in range(R):
        for c in range(C):
            time += CHAR_TO_TIME.get(grid[r][c], 0) * (1 + r + c * 1000)
    return time


print_grid()
while True:
    if not populate():
        break
print_grid()

dots = []
for r in range(R):
    for c in range(C):
        if grid[r][c] == '.':
            dots.append((r, c))
        if grid[r][c] != '#':
            non_walls.append((r, c))
NON_WALL_COUNT = len(non_walls)
print(populate2(dots[0], None, set()))

print_grid()
print(to_print_time())
print(len(non_walls))
