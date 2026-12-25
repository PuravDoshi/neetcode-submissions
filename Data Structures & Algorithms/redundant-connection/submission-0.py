class DisjointSet:
    def __init__(self, n):
        self.parent = [0] * (n+1)
        for i in range(0, n+1):
            self.parent[i] = i
        self.rank = [0] * (n+1)

    def find(self, node):
        if self.parent[node] == node:
            return self.parent[node]
        self.parent[node] = self.find(self.parent[node])
        return self.parent[node]

    def union(self, x, y):
        pu = self.find(x)
        pv = self.find(y)
        if pu == pv:
            return False
        if self.rank[pu] < self.rank[pv]:
            self.parent[pu] = pv
        elif self.rank[pu] > self.rank[pv]:
            self.parent[pv] = pu
        else:
            self.parent[pv] = pu
            self.rank[pu] = self.rank[pu] + 1
        return True
        

class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        myset = set()
        for i in edges:
            for j in i:
                myset.add(j)
        n = len(myset)
        ds = DisjointSet(n)
        for i,j in edges:
            if ds.union(i,j) == False:
                return [i,j]