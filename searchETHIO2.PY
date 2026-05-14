# Import deque (double-ended queue) for efficient BFS operations
from collections import deque

# Graph definition using adjacency list
# Each node points to its neighbors
graph = {
    'E': ['T'],   # E connects to T
    'T': ['H'],   # T connects to H
    'H': ['I'],   # H connects to I
    'I': ['O'],   # I connects to O
    'O': ['P'],   # O connects to P
    'P': ['i'],   # P connects to i
    'i': ['A'],   # i connects to A
    'A': []       # A is the goal node (no neighbors)
}

# -------- DFS (Depth First Search) --------
def dfs(graph, start, goal, path=[]):
    # Add current node to the path
    path = path + [start]

    # If start node is the goal, return the path
    if start == goal:
        return path

    # Loop through neighbors of the current node
    for neighbor in graph.get(start, []):
        # Check if neighbor is not already visited
        if neighbor not in path:
            # Recursive call to continue DFS
            result = dfs(graph, neighbor, goal, path)
            # If a path is found, return it
            if result:
                return result

    # If no path found, return None
    return None


# -------- BFS (Breadth First Search) --------
def bfs(graph, start, goal):
    # Initialize queue with the starting node as a path
    queue = deque([[start]])

    # Set to keep track of visited nodes
    visited = set()

    # Loop until queue is empty
    while queue:
        # Remove first path from queue
        path = queue.popleft()

        # Get the last node in the path
        node = path[-1]

        # If goal is reached, return the path
        if node == goal:
            return path

        # If node has not been visited
        if node not in visited:
            visited.add(node)

            # Add all neighbors to the queue
            for neighbor in graph.get(node, []):
                # Create a new path including the neighbor
                new_path = list(path)
                new_path.append(neighbor)

                # Add new path to queue
                queue.append(new_path)

    # If no path found, return None
    return None


# Define starting node and goal node
start = 'E'
goal = 'A'

# Call DFS function
dfs_path = dfs(graph, start, goal)

# Call BFS function
bfs_path = bfs(graph, start, goal)

# Print DFS results
print("DFS Path:", dfs_path)                # List format
print("DFS Output:", "".join(dfs_path))    # Combined as string

# Print BFS results
print("BFS Path:", bfs_path)               # List format
print("BFS Output:", "".join(bfs_path))    # Combined as string