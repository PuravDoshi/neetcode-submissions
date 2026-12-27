class DisjointSet:
    def __init__(self,n):
        self.rank = [0] * n
        self.parent = [0] * n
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

class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        ds = DisjointSet(n)
        for i,j in edges:
            temp = ds.union(i,j)
            if temp == False:
                return False

        count = 0
        for i in range(n):
            if ds.find(i) == i:
                count = count + 1
        if count > 1:
            return False
        return True