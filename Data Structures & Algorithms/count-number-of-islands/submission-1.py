class Solution:
    def bfs(self, grid, visited, rows, cols, r, c):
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
                if grid[new_x][new_y] == "0":
                    continue
                if visited[new_x][new_y] == 1:
                    continue
                queue.append((new_x, new_y))
                visited[new_x][new_y] = 1
        return visited

    def numIslands(self, grid: List[List[str]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        visited = []
        for i in range(rows):
            temp = []
            for j in range(cols):
                temp.append(0)
            visited.append(temp)

        count = 0
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == "1" and visited[i][j] == 0:
                    visited = self.bfs(grid, visited, rows, cols, i, j)
                    count = count + 1
        return count