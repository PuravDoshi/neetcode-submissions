class Solution:
    def dfs(self, adj, visited, node):
        visited[node] = 1
        for i in adj[node]:
            if visited[i] == 0:
                visited = self.dfs(adj, visited, i)
        return visited

    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = []

        for i in range(n):
            adj.append([])
        for u,v in edges:
            adj[u].append(v)
            adj[v].append(u)
        
        visited = [0] * n
        count = 0
        for i in range(n):
            if visited[i] == 0:
                count = count + 1
                visited = self.dfs(adj, visited, i)
        return count