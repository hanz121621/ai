# Question 3: A* Search from Bole International Airport to Torhayloch Hospital

import heapq

# Graph: S = Start (Bole Airport), G = Goal (Torhayloch Hospital)
graph = {
    'S': [('N1', 5.0)],
    'N1': [('N2', 4.0)],
    'N2': [('N3', 3.0)],
    'N3': [('N4', 2.5)],
    'N4': [('G', 1.5)],
    'G': []
}

# Heuristic values (estimated remaining distance to goal)
heuristic = {'S': 16.0, 'N1': 11.0, 'N2': 7.0, 'N3': 4.0, 'N4': 1.5, 'G': 0.0}

def a_star(graph, start, goal, heuristic):
    open_list = []
    heapq.heappush(open_list, (heuristic[start], 0, start, [start]))  # (f, g, node, path)
    g_score = {start: 0}
    
    while open_list:
        _, current_g, current, path = heapq.heappop(open_list)
        
        if current == goal:
            return path, current_g
        
        for neighbor, cost in graph.get(current, []):
            tentative_g = current_g + cost
            if tentative_g < g_score.get(neighbor, float('inf')):
                g_score[neighbor] = tentative_g
                f = tentative_g + heuristic[neighbor]
                heapq.heappush(open_list, (f, tentative_g, neighbor, path + [neighbor]))
    return None, None

# Run A* Search
path, cost = a_star(graph, 'S', 'G', heuristic)

# Fixed version - using simple "->" instead of arrow
print("Best Path found by A* Search:")
print(" -> ".join(path))
print("\nMinimum total distance (cost):", cost, "km")

print("\nNode Explanation:")
print("S  = Bole International Airport (Start)")
print("N1 = Bole Medhanealem Area")
print("N2 = Meskel Square")
print("N3 = Mexico Square")
print("N4 = Lideta Junction")
print("G  = Torhayloch Hospital (Goal)")