# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        queue = deque([])
        if root is not None:
            queue.append(root)
        res = []
        while len(queue) > 0:
            n = len(queue)
            level = []
            for i in range(n):
                e = queue.popleft()
                if e is not None:
                    level.append(e.val)
                    if e.left is not None:
                        queue.append(e.left)
                    if e.right is not None:
                        queue.append(e.right)
            if level is not None:
                res.append(level)
        return res