class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        minutes = 0
        fresh = 0
        rows = len(grid)
        cols = len(grid[0])
        queue = deque([])
        visited = []
        for r in range(rows):
            temp = []
            for c in range(cols):
                temp.append(0)
            visited.append(temp)
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    queue.append((r,c))
                if grid[r][c] == 1:
                    fresh = fresh + 1
        while len(queue) != 0 and fresh > 0:
            level = len(queue)
            minutes = minutes + 1
            for i in range(level):
                x,y = queue.popleft()
                visited[x][y] = 1
                for i,j in [(-1,0),(0,-1),(1,0),(0,1)]:
                    new_x = x+i
                    new_y = y+j
                    if new_x < 0 or new_x >= rows or new_y < 0 or new_y >= cols:
                        continue
                    if grid[new_x][new_y] != 1:
                        continue
                    if visited[new_x][new_y] == 1:
                        continue
                    queue.append((new_x,new_y))
                    visited[new_x][new_y] = 1
                    fresh = fresh - 1
        if fresh > 0:
            return -1
        return minutes