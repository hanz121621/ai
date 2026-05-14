# A* Algorithm (Simple version)

# Graph with distances (g cost between nodes)
graph = {
    'Airport': {'Bole': 2},
    'Bole': {'Meskel': 3},
    'Meskel': {'Mexico': 2},
    'Mexico': {'Torhayloch': 3},
    'Torhayloch': {'Hospital': 1},
    'Hospital': {}
}

# Heuristic values (h(n))
heuristic = {
    'Airport': 11,
    'Bole': 9,
    'Meskel': 6,
    'Mexico': 4,
    'Torhayloch': 1,
    'Hospital': 0
}

def a_star(start, goal):
    open_list = [start]
    closed_list = []
    
    g = {start: 0}  # distance from start
    parent = {start: None}

    while open_list:
        # find node with lowest f(n) = g + h
        current = min(open_list, key=lambda node: g[node] + heuristic[node])

        if current == goal:
            # reconstruct path
            path = []
            while current:
                path.append(current)
                current = parent[current]
            return path[::-1]

        open_list.remove(current)
        closed_list.append(current)

        for neighbor in graph[current]:
            cost = g[current] + graph[current][neighbor]

            if neighbor not in open_list and neighbor not in closed_list:
                open_list.append(neighbor)
                parent[neighbor] = current
                g[neighbor] = cost

            elif cost < g.get(neighbor, float('inf')):
                g[neighbor] = cost
                parent[neighbor] = current

    return None


# Run A*
path = a_star('Airport', 'Hospital')

print("Shortest Path:", " -> ".join(path))