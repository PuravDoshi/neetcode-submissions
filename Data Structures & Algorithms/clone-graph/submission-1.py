"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if node is None:
            return None

        hash_map = {}
        def dfs(node):
            if node in hash_map:
                return hash_map[node]
            copy = Node(node.val)
            hash_map[node] = copy
            for n in node.neighbors:
                copy.neighbors.append(dfs(n))
            return copy
        a = dfs(node)
        return a