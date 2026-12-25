class Solution:
    def dfs(self, node, adj, visited):
        visited[node] = 1
        for i in adj[node]:
            if visited[i] == 0:
                visited = self.dfs(i, adj, visited)
        return visited
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = []
        for i in range(n):
            adj.append([])
        for i,j in edges:
            adj[i].append(j)
            adj[j].append(i)
        count = 0
        visited= [0] * n
        for i in range(n):
            if visited[i] == 0:
                count = count + 1
                visited = self.dfs(i, adj, visited)
        return count