class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adj = []
        for i in range(numCourses):
            adj.append([])
        for u,v in prerequisites:
            adj[v].append(u)
        indegrees = [0] * numCourses
        for i in range(numCourses):
            for j in adj[i]:
                indegrees[j] = indegrees[j] + 1
        queue = deque([])
        for i in range(numCourses):
            if indegrees[i] == 0:
                queue.append(i)
        result = []
        while len(queue) != 0:
            temp = queue.popleft()
            result.append(temp)
            for i in adj[temp]:
                indegrees[i] = indegrees[i] - 1
                if indegrees[i] == 0:
                    queue.append(i)
        if len(result) != numCourses:
            return []
        return result