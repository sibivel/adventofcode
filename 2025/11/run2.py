import sys


def dfs(graph, node, dac, fft, memo):
    if node == 'out':
        return 1 if dac and fft else 0
    
    dac |= node == 'dac'
    fft |= node == 'fft'
    
    key = (node, dac, fft)
    if key in memo:
        return memo[key]
    
    memo[key] = sum([dfs(graph, child, dac, fft, memo) for child in graph[node]])
    return memo[key]


inputs = [line.strip() for line in sys.stdin]

R = len(inputs)
count = 0
graph = {}
for line in inputs:
    node, children = line.split(':')
    children = children.strip().split()
    graph[node] = children

print(dfs(graph, 'svr', False, False, {}))
