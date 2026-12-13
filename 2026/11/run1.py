import sys
inputs = [line.strip() for line in sys.stdin]

acc = 2026

def eval_condition(splits):
    if 'if' not in splits:
        return True
    op = splits[7]
    x = int(splits[8])
    if op == '>':
        return acc > x
    else:
        return acc < x

def eval_operation(splits):
    op = splits[3]
    if op == '+':
        x = int(splits[4])
        return acc + x
    else:
        x = int(splits[2])
        return x - acc

for line in inputs:
    splits = line.split(' ')

    if not eval_condition(splits):
        continue
    acc = eval_operation(splits)
    print(acc)
    
