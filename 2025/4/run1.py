import sys

inputs = [line.strip() for line in sys.stdin]

R = len(inputs)
C = len(inputs[0])

count = 0
for r in range(R):
    for c in range(C):
        if inputs[r][c] == '.':
            continue
        tpCount = 0
        for dr in range(r-1, r+2):
            for dc in range(c-1, c+2):
                if dr >= 0 and dr < R and dc >= 0 and dc < C and inputs[dr][dc] == '@':
                    tpCount += 1
        if tpCount < 5:
            count += 1
            
print(count)
    
    
