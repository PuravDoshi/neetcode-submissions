class Solution:
    def bfs(self, queue, grid, visited, rows, cols):
        while len(queue) != 0:
            x,y = queue.popleft()
            for i,j in [(-1,0),(0,-1),(1,0),(0,1)]:
                new_x = x+i
                new_y = y+j
                if new_x < 0 or new_x >= rows or new_y < 0 or new_y >= cols:
                    continue
                if grid[new_x][new_y] != 2147483647:
                    continue
                if visited[new_x][new_y] != float("inf"):
                    continue
                queue.append((new_x,new_y))
                visited[new_x][new_y] = visited[x][y] + 1
        return visited
            
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        rows = len(grid)
        cols = len(grid[0])
        queue = deque([])
        visited = []
        for r in range(rows):
            temp = []
            for c in range(cols):
                temp.append(float("inf"))
            visited.append(temp)
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    queue.append((r,c))
                    visited[r][c] = 0
        visited = self.bfs(queue, grid, visited, rows, cols)
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2147483647 and visited[r][c] != float("inf"):
                    grid[r][c] = visited[r][c]