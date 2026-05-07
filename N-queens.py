def solve(board, row , n):
    if row == n:
       for i in range(n):
           for j in range (n):
               if(board[i] == j):
                   print("Q", end = ' ')
               else:
                   print(".", end = ' ')
           print()
       print()
       return
                   
    
    for col in range (n):
        safe = True

        for i in range (row):
            if board[i] == col:
                safe = False

        for i in range (row):
            if abs(board[i] - col) == abs(i - row):
                safe = False
            
        if safe:
            board[row] = col
            solve(board, row+1, n)

n =4
board = [-1]*n
solve(board , 0 , n)