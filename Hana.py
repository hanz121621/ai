# Graph to form: H A N A  N I G U S S I E

graph = {
    'H': ['A1'],
    'A1': ['N1'],
    'N1': ['A2'],
    'A2': ['N2'],
    'N2': ['I'],
    'I': ['G'],
    'G': ['U'],
    'U': ['S1'],
    'S1': ['S2'],
    'S2': ['I2'],
    'I2': ['E'],
    'E': []
}

# -------- DFS --------
def dfs(graph, node, visited):
    if node not in visited:
        print(node[0], end="")   # print only letter
        visited.add(node)
        for neighbor in graph[node]:
            dfs(graph, neighbor, visited)

# -------- BFS --------
from collections import deque

def bfs(graph, start):
    visited = set()
    queue = deque([start])

    while queue:
        node = queue.popleft()
        if node not in visited:
            print(node[0], end="")  # print only letter
            visited.add(node)
            for neighbor in graph[node]:
                queue.append(neighbor)

# -------- Run --------
print("DFS:", end=" ")
dfs(graph, 'H', set())

print("\nBFS:", end=" ")
bfs(graph, 'H')