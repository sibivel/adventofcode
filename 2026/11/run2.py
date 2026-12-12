import sys
import numpy as np

inputs = [line.strip() for line in sys.stdin]
inputs = list(reversed(inputs))


def can_keep_acc(acc, splits):
    if 'if' not in splits:
        return False
    op = splits[7]
    x = int(splits[8])
    if op == '>':
        return acc <= x
    else:
        return acc >= x

def eval_condition(acc, splits):
    if 'if' not in splits:
        return True
    op = splits[7]
    x = int(splits[8])
    if op == '>':
        return acc > x
    else:
        return acc < x

def reverse_operation(acc, splits):
    op = splits[3]
    if op == '+':
        x = int(splits[4])
        return acc - x
    else:
        x = int(splits[2])
        return x - acc

def eval_operation(splits):
    op = splits[3]
    if op == '+':
        x = int(splits[4])
        return acc + x
    else:
        x = int(splits[2])
        return x - acc

def handle(acc, splits):
    next_accs = []
    if can_keep_acc(acc, splits):
        next_accs.append(acc)
    new_acc = reverse_operation(acc, splits)
    if eval_condition(new_acc, splits):
        next_accs.append(new_acc)
    return next_accs
    


accs = [2026]
n = 0
for line in inputs:
    splits = line.split(' ')
    next_accs = []
    for acc in accs:
        next_accs.extend(handle(acc, splits))
    accs = set(next_accs)
    # print(accs)
    n += 1
    print(n, len(accs))
print(n, len(accs))
    
