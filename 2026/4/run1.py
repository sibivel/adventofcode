import sys
inputs = [line.strip() for line in sys.stdin]


def tryLen(l, input):
    sol = [0] * l
    for i in range(len(input)):
        if input[i] == '?':
            continue
        j = i % l
        if not sol[j]:
            sol[j] = input[i]
        elif sol[j] != input[i]:
            return False
    return True


total = 0
for input in inputs:
    for l in range(1, len(input)+1):
        if tryLen(l, input):
            total += l
            break
    # total += len(input)
print(total)
