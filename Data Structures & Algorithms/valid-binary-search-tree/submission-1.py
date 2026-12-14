# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def __init__(self):
        self.arr = []
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        a = []
        def inorder(root):
            if root is None:
                return None
            inorder(root.left)
            a.append(root.val)
            inorder(root.right)
            return a
        b = inorder(root)
        n = len(b)
        for i in range(1,n):
            if b[i] <= b[i-1]:
                return False
        return True