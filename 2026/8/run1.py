import sys
inputs = [line.strip() for line in sys.stdin]

seed = inputs[0].split(' ')[-1]
start = int(inputs[1].split(' ')[-1]) - 1
length = int(inputs[2].split(' ')[-1])

def generate_string(seed, length):
    s = seed
    i = 1
    while len(s) < length:
        sub = s[i-1:2*i-1]
        s += sub[::-1]
        i += 1
    return s

full_string = generate_string(seed, start + length)
print(full_string)
print(full_string[start:start+length])
    