import sys


def dfs(graph, node):
    if node == 'out':
        return 1
    return sum([dfs(graph, child) for child in graph[node]])


inputs = [line.strip() for line in sys.stdin]

R = len(inputs)
count = 0
graph = {}
for line in inputs:
    node, children = line.split(':')
    children = children.strip().split()
    graph[node] = children

print(dfs(graph, 'you'))
