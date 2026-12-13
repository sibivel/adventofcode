import sys

inputs = [line.strip() for line in sys.stdin]
inputs = list(reversed(inputs))

def in_bound(x, bounds):
    start, stop = bounds
    return x >= start and x <= stop

def can_keep_acc(acc, splits):
    if 'if' not in splits:
        return []
    op = splits[7]
    x = int(splits[8])
    if in_bound(x, acc):
        if op == '>':
            return [(acc[0], x)]
        else:
            return [(x, acc[1])]
    else:
        if op == '>' and x > acc[1]:
            return [acc]
        elif op == '<' and x < acc[0]:
            return [acc]
        return []

def eval_condition(acc, splits):
    if 'if' not in splits:
        return [acc]
    op = splits[7]
    x = int(splits[8])
    if in_bound(x, acc):
        if op == '>' and x < acc[1]:
            return [(x+1, acc[1])]
        elif op == '<' and x > acc[0]:
            return [(acc[0], x-1)]
        return []
    if op == '>' and acc[0] > x:
        return [acc]
    elif op == '<' and acc[1] < x:
        return [acc]
    return []

def reverse_operation(acc, splits):
    op = splits[3]
    if op == '+':
        x = int(splits[4])
        return tuple(sorted([acc[0] - x, acc[1] - x]))
    else:
        x = int(splits[2])
        return tuple(sorted([x - acc[0], x-acc[1]]))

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
    next_accs.extend(can_keep_acc(acc, splits))
    new_acc = reverse_operation(acc, splits)
    next_accs.extend(eval_condition(new_acc, splits))
    return next_accs
    
def merge(accs):
    new_accs = []
    acc = list(accs[0])
    for acc2 in accs:
        if acc2[0] <= acc[1]+1:
            acc[1] = max(acc2[1], acc[1])
        else:
            new_accs.append(tuple(acc))
            acc = list(acc2)
    new_accs.append(tuple(acc))
    return new_accs

def count(accs):
    c = 0
    for acc in accs:
        c += acc[1] - acc[0] + 1
    return c
accs = [(2026, 2026)]
n = 0
for line in inputs:
    splits = line.split(' ')
    next_accs = []
    for acc in accs:
        next_accs.extend(handle(acc, splits))
    accs = merge(sorted(set(next_accs)))
    n += 1
    print(n, len(accs))

print(accs)
print(count(accs), len(accs), n)
