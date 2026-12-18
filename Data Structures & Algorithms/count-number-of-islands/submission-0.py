class Solution:
    def bfs(self, grid, visited, r, c, row, col):
        queue = deque([])
        queue.append((r,c))
        visited[r][c] = 1
        while len(queue) != 0:
            x,y = queue.popleft()
            for i,j in [(-1,0),(0,-1),(1,0),(0,1)]:
                new_x = x + i
                new_y = y + j
                if new_x < 0 or new_x >= row or new_y < 0 or new_y >= col:
                    continue
                if grid[new_x][new_y] == "0":
                    continue
                if visited[new_x][new_y] == 1:
                    continue
                visited[new_x][new_y] = 1
                queue.append((new_x,new_y))
        return visited

    def numIslands(self, grid: List[List[str]]) -> int:
        if grid is None:
            return None
        row = len(grid)
        col = len(grid[0])
        visited = []
        for r in range(row):
            temp = []
            for c in range(col):
                temp.append(0)
            visited.append(temp)
        count = 0
        for r in range(row):
            for c in range(col):
                if grid[r][c] == "1" and visited[r][c] == 0:
                    visited = self.bfs(grid, visited, r, c, row, col)
                    count = count + 1
        return count
