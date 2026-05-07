#implement a bfs and dfs algorithm using undirected graph and develop recursive algorithm for searchig 
#all veritices in graph


# graph = {
#     1 : [2,3],
#     2 : [4,5],
#     3 : [],
#     4 : [],
#     5 : []

# }

# visited = set()
# def dfs(node):
#     if node not in visited:
#         print(node, end = ' ')
#         visited.add(node)

#         for neighbour in graph[node]:
#             dfs(neighbour)

# def bfs(start):
#     visited = []
#     queue = [start]

#     while queue:
#         node = queue.pop(0)

#         if node not in visited:
#             print(node, end = " ")
#             visited.append(node)

#             for neighbour in graph[node]:
#                 queue.append(neighbour)

# print("DFS = ")
# dfs(1)

# print("\nBFS")
# bfs(1)



#implement a A* algorithm for any game search algorithm
# graph = {
#     'A' :[('B' ,1),('C',3)],
#     'B' :[('D',1)],
#     'C' :[('D',1)],
#     'D' :[]
# }

# heuristic ={
#     'A' : 3,
#     'B' : 1,
#     'C' : 1,
#     'D' :0
# }

# def Astar(start, goal):
#     open_list = [start]
#     cost = {start:0}
#     parent = {start : None}

#     while open_list:
#         current = open_list[0]

#         for node in open_list:
#             if cost[node] + heuristic[node] < cost[current] + heuristic[current]:
#                 current = node
#         open_list.remove(current)


#         if current == goal:
#             path = []
#             while current:
#                 path.append(current)
#                 current = parent[current]

#             path.reverse()
#             print("path :" , "->".join(path))
#             return 
        
#         for neighbour , weight in graph[current]:
#             new_cost = cost[current] + weight

#         if neighbour not in cost or new_cost < cost[neighbour]:
#             cost[neighbour] = new_cost
#             parent[neighbour] = current
#             open_list.append(neighbour)

# Astar('A','D')


#selection sort

# def selection_sort(arr):
#     n = len(arr)

#     for i in range (n):
#         min_index = i

#         for j in range(i+1,n):
#             if arr[j] < arr[min_index]:
#                 min_index = j

#         arr[i], arr[min_index] = arr[min_index], arr[i]
#     return arr

# arr = [1,4,3,2,56,8]
# print("Sorted array =",selection_sort(arr))


# n queens


# def nQueens(board,row ,n):
#     if row ==n:
#         for i in range(n):
#             for j in range (n):
#                 if board[i] == j:
#                     print("Q", end = " ")
#                 else:
#                     print(".",end =" ")
#             print()
#         print()
#         return 
    
#     for col in range (n):
#         safe = True

#         for i in range (row):
#             if board[i] == col:
#                 safe = False
            
#         for i in range (row):
#             if abs(board[i] - col) == abs(i - row):
#                 safe = False

#         if safe:
#             board[row] = col
#             nQueens(board, row+1 , n)

# n = 4
# board =[-1]*n
# nQueens(board,0,)




# def medical_expert_system():
#     print("Welcome to medical expert system:")


#     fever = input("DO YOU HAVE A FEVER:(YES/NO)")
#     cough = input("DO YOU HAVE A COUGH(YES/NO):")
#     headach = input("DO YOU HAVE A HEAD ACH (YES/NO)")
#     stomach_pain =input("DO YOU HAVE A STOMACH PAIN(YES/NO)")

#     if fever == "yes" and cough == "yes":
#         print("DIAGONISIS : you are suffering from flu")
    
#     elif fever == "yes" and headach =="yes":
#         print("you are suffering from viral flu")

#     elif stomach_pain == "yes":
#         print("you are suffering from grastic problem")

#     else:
#         print("you are normal")

# medical_expert_system()


def chatbot():
    print("Welcome to chatbot")
    print("Type exit to left the chat")

    while True:
        user = input("YOU :").lower()

        if user =="exit":
            print("Thank you have a great day")
            break

        elif "hii" in user or "hello" in user:
            print("hie, How can i help you")

        elif "product" in user :
            print("Our products are electronic , cloths and accessories")

        elif "price" in user:
            print("the price range is from 500 to 5000")
        
        elif "order" in user:
            print("you can order on our official website")
        
        else:
            print("I cannnot understand can you rephrase")

chatbot()