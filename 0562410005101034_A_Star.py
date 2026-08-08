# Md. Murad Ahmed Tahmim
# ID: 0562410005101034

# Define the Graph
graph = {
    'A': {'B': 1, 'C': 4},
    'B': {'D': 2, 'E': 5},
    'C': {'F': 3},
    'D': {'G': 4},
    'E': {'G': 2},
    'F': {'G': 1},
    'G': {}
}

# The Heuristic Function
heuristic = {
    'A': 7,
    'B': 6,
    'C': 4,
    'D': 4,
    'E': 2,
    'F': 1,
    'G': 0
}

def astar(start, goal):

    open_list = [(heuristic[start], start)]

    closed_set = set()

    g_score = {}
    for node in graph:
        g_score[node] = float('inf')
    g_score[start] = 0

    f_score = {}
    for node in graph:
        f_score[node] = float('inf')
    f_score[start] = heuristic[start]

    parent = {}

    while open_list:

        current = min(open_list)
        open_list.remove(current)
        current = current[1]

        if current == goal:

            path = []

            while current in parent:
                path.append(current)
                current = parent[current]

            path.append(start)
            path.reverse()

            print("\nShortest Path:", " -> ".join(path))
            print("Total Path Cost:", g_score[goal])
            return

        closed_set.add(current)

        for neighbor, cost in graph[current].items():

            if neighbor in closed_set:
                continue

            tentative_g = g_score[current] + cost

            if tentative_g < g_score[neighbor]:

                parent[neighbor] = current
                g_score[neighbor] = tentative_g
                f_score[neighbor] = tentative_g + heuristic[neighbor]

                found = False
                for item in open_list:
                    if item[1] == neighbor:
                        found = True
                        break

                if not found:
                    open_list.append((f_score[neighbor], neighbor))

    print("No Path Exists")

start = input("Enter Start Node: ").upper()
goal = input("Enter Goal Node: ").upper()

astar(start, goal)



