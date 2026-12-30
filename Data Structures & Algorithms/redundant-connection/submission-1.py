class DisjointSet:
    def __init__(self,n):
        self.rank = [0] * (n + 1)
        self.parent = [0] * (n + 1)
        for i in range(n):
            self.parent[i] = i
    
    def find(self,x):
        if self.parent[x] == x:
            return x
        self.parent[x] = self.find(self.parent[x])
        return self.parent[x]
    
    def union(self,x,y):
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
        for u,v in edges:
            myset.add(u)
            myset.add(v)
        n = len(myset)
        ds = DisjointSet(n)
        for i,j in edges:
            if ds.union(i,j) == False:
                return [i,j]
        