import sys
inputs = [line.strip() for line in sys.stdin]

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
        return available_to_char((up_port, down_port, left_port, right_port))
    up_available = up_port or up == '.'
    down_available = down_port or down == '.'
    left_available = left_port or left == '.'
    right_available = right_port or right == '.'
    available = len([n for n in [up_available, down_available,
                    left_available, right_available] if n])
    if available == 2:
        return available_to_char((up_available, down_available, left_available, right_available))
    return '.'


def available_to_char(neighbor_availability):
    up, down, left, right = neighbor_availability
    if up and down:
        return '|'
    if left and right:
        return '-'
    if right and down:
        return 'F'
    if left and down:
        return '7'
    if up and right:
        return 'L'
    if left and up:
        return 'J'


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
print(to_print_time())