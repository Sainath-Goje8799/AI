graph = {
    1: [2,3],
    2: [4,5],
    3: [],
    4: [],
    5: []
}

visited = set()
def dfs(node):
    if node not in visited:
        print(node, end = " ")
        visited.add(node)

        for neighbour in graph[node]:
            dfs(neighbour)


def bfs(start):
    bvisited = []
    queue = [start]

    while queue:
        node = queue.pop(0)

        if node not in bvisited:
            print(node , end =" ")
            bvisited.append(node)

            for bneighbour in graph[node]:
                queue.append(bneighbour)
    
print("DFS traversal is ")
dfs(1)

print("\nBFS traversal is ")
bfs(1)

