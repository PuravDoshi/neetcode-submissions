class Solution:
    def bfs(self, grid, visited, rows, cols, r, c):
        queue = deque([])
        queue.append((r,c))
        visited[r][c] = 1
        temp = 1
        while len(queue) != 0:
            x,y = queue.popleft()
            for i,j in [(-1,0),(0,-1),(1,0),(0,1)]:
                new_x = x+i
                new_y = y+j
                if new_x < 0 or new_x >= rows or new_y < 0 or new_y >= cols:
                    continue
                if visited[new_x][new_y] == 1:
                    continue
                if grid[new_x][new_y] == 0:
                    continue
                queue.append((new_x, new_y))
                visited[new_x][new_y] = 1
                temp = temp + 1
        return temp

    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        visited = []
        for r in range(rows):
            temp = []
            for c in range(cols):
                temp.append(0)
            visited.append(temp)
        count = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    if visited[r][c] == 0:
                        count = max(count, self.bfs(grid, visited, rows, cols, r, c))
        return count