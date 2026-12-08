import sys
import math
inputs = [line.strip() for line in sys.stdin]

seed = inputs[0].split(' ')[-1]
N = len(seed)
start = int(inputs[1].split(' ')[-1])
length = int(inputs[2].split(' ')[-1])

start = 10**14 + start - 1


def get_iteration(s):
    return int(-1 + math.sqrt(1+8*(s-N))) // 2


def get_chars_after_iteration(n):
    return (n * (n+1) // 2) + N


indexes = list(range(start, start+length))


def convert(true_index):
    iteration = get_iteration(true_index)+1
    iteration_start = get_chars_after_iteration(iteration-1)
    index = true_index - iteration_start
    reversed_index = iteration - index - 1
    return iteration - 1 + reversed_index


while max(indexes) >= len(seed):
    new_indexes = []
    for i in indexes:
        if i >= len(seed):
            new_indexes.append(convert(i))
        else:
            new_indexes.append(i)
    indexes = new_indexes
print(indexes)
print(''.join(seed[i] for i in indexes))
