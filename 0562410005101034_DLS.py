# Md. Murad Ahmed Tahmim
# ID: 0562410005101034

# Define the Graph
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': ['G'],
    'E': ['H'],
    'F': ['I'],
    'G': [],
    'H': [],
    'I': []
}

# Recursive DLS Function
def dls(current, goal, level, limit, visited):

    visited.add(current)

    if current == goal:
        return True

    if level == limit:
        return False

    for neighbor in graph[current]:
        if neighbor not in visited:
            if dls(neighbor, goal, level + 1, limit, visited):
                return True

    return False


start = input("Enter Start Node: ").upper()
goal = input("Enter Goal Node: ").upper()
limit = int(input("Enter Depth Limit: "))

visited = set()

if dls(start, goal, 0, limit, visited):
    print("Goal Found")
else:
    print("Goal Not Found Within Depth Limit")