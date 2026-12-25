class Solution:
    def bfs(self, board, visited, rows, cols, r, c):
        queue = deque([])
        queue.append((r,c))
        visited[r][c] = 1
        while len(queue) != 0:
            x,y = queue.popleft()
            for i,j in [(-1,0),(0,-1),(1,0),(0,1)]:
                new_x = x+i
                new_y = y+j
                if new_x < 0 or new_x >= rows or new_y < 0 or new_y >= cols:
                    continue
                if board[new_x][new_y] == "X":
                    continue
                if visited[new_x][new_y] == 1:
                    continue
                queue.append((new_x,new_y))
                visited[new_x][new_y] = 1
        return visited

    def solve(self, board: List[List[str]]) -> None:
        rows = len(board)
        cols = len(board[0])
        visited = []
        for r in range(rows):
            temp = []
            for c in range(cols):
                temp.append(0)
            visited.append(temp)
        for r in range(rows):
            for c in range(cols):
                if r == 0 or r == rows - 1 or c == 0 or c == cols - 1:
                    if board[r][c] == "O":
                        if visited[r][c] == 0:
                            visited = self.bfs(board, visited, rows, cols, r, c) 
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == "O":
                    if visited[r][c] == 0:
                        board[r][c] = "X"