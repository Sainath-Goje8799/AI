graph = {
    'A' : [('B', 1), ('C',3)],
    'B' : [('D',1)],
    'C' : [('D' ,1)],
    'D' : [] 
}

heuristic = {
    'A' : 3,
    'B' : 1,
    'C' : 1,
    'D' : 0
}

def Astar(start,goal):
    open_list = [start]
    cost = {start: 0}
    parent = {start: None}   

    while open_list:
        current = open_list[0]

        for node in open_list:
            if cost[node] + heuristic[node] < cost[current] + heuristic[current]:
                current = node 

        open_list.remove(current)

        if current == goal:
            path = []
            while current:
                path.append(current)
                current = parent[current]
            
            path.reverse()
            print("Path:", " → ".join(path))
            return
        
        for neighbour, weight in graph[current]:
            new_cost = cost[current] + weight

        if neighbour not in cost or new_cost < cost[neighbour]:
            cost[neighbour] = new_cost
            parent[neighbour] = current
            open_list.append(neighbour)

Astar('A' , 'D')

        