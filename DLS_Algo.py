n = int(input("number of nodes: "))
m = int(input("number of edges: "))

arr = [[-1 for i in range(n)] for j in range(n)]

for i in range(n):
    arr[i][i] = 0

for i in range(m):
    print("for edge :", i+1)
    v1 = int(input())
    v2 = int(input())
    arr[v1][v2] = 1
    arr[v2][v1] = 1

def dls(sn, level, limit, visited):
    visited[sn] = True
    print(sn)

    if level == limit:
        return

    for i in range(n):
        if arr[sn][i] == 1 and not visited[i]:
            dls(i, level + 1, limit, visited)

limit = int(input("depth limit: "))
visited = [False] * n
dls(0, 0, limit, visited)