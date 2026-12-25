class Solution:
    def bfs(self, myset, queue, heights, visited, rows, cols):
        while len(queue) != 0:
            x,y = queue.popleft()
            myset.add((x,y))
            visited[x][y] = 1
            for i, j in [(-1,0),(0,-1),(1,0),(0,1)]:
                new_x = x+i
                new_y = y+j
                if new_x < 0 or new_x >= rows or new_y < 0 or new_y >= cols:
                    continue
                if visited[new_x][new_y] == 1:
                    continue
                if heights[new_x][new_y] < heights[x][y]:
                    continue
                queue.append((new_x, new_y))
                visited[new_x][new_y] = 1
        return myset

    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rows = len(heights)
        cols = len(heights[0])
        pacific_start = (0,0)
        atlantic_start = (rows-1, cols-1)
        pacific = set()
        atlantic = set()
        visited_pacific = []
        for r in range(rows):
            temp = []
            for c in range(cols):
                temp.append(0)
            visited_pacific.append(temp)

        visited_atlantic = []
        for r in range(rows):
            temp = []
            for c in range(cols):
                temp.append(0)
            visited_atlantic.append(temp)
        
        pacific_queue = deque([])
        atlantic_queue = deque([])
        for r in range(rows):
            for c in range(cols):
                if r == 0 or c == 0:
                    pacific_queue.append((r,c))
                if r == rows-1 or c == cols-1:
                    atlantic_queue.append((r,c))
        pacific = self.bfs(pacific, pacific_queue, heights, visited_pacific, rows, cols)
        atlantic = self.bfs(atlantic, atlantic_queue, heights, visited_atlantic, rows, cols)

        final = []
        for r in range(rows):
            for c in range(cols):
                if (r,c) in pacific and (r,c) in atlantic:
                    final.append(list((r,c)))
        return final