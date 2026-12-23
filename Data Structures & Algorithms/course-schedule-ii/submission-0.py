class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        indegrees = [0] * numCourses
        adj = []
        for i in range(numCourses):
            adj.append([])
        result = []
        queue = deque([])
        for u,v in prerequisites:
            adj[v].append(u)
            indegrees[u] = indegrees[u] + 1
        for i in range(numCourses):
            if indegrees[i] == 0:
                queue.append(i)
        while len(queue) != 0:
            x = queue.popleft()
            result.append(x)
            for i in adj[x]:
                indegrees[i] = indegrees[i] - 1
                if indegrees[i] == 0:
                    queue.append(i)
        if len(result) != numCourses:
            return []
        return result