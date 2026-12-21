class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        minutes = 0
        rows = len(grid)
        cols = len(grid[0])
        queue = deque([])
        minutes = 0
        fresh = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    queue.append((r,c))
                elif grid[r][c] == 1:
                    fresh = fresh + 1
        while len(queue) != 0 and fresh > 0:
            rotten = len(queue)
            minutes = minutes + 1
            for temp in range(rotten):
                i,j = queue.popleft()
                for x,y in [(-1,0),(0,-1),(1,0),(0,1)]:
                    new_x = x+i
                    new_y = y+j
                    if new_x < 0 or new_x >= rows or new_y < 0 or new_y >= cols:
                        continue
                    if grid[new_x][new_y] != 1:
                        continue
                    queue.append((new_x, new_y))
                    grid[new_x][new_y] = 2
                    fresh = fresh - 1
        if fresh > 0:
            return -1
        return minutes