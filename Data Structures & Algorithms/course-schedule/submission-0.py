class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = []
        for i in range(numCourses):
            adj.append([])
        result = []
        indegrees = [0] * numCourses
        for u,v in prerequisites:
            adj[v].append(u)
            indegrees[u] = indegrees[u] + 1
        queue = deque([])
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
        return len(result) == numCourses