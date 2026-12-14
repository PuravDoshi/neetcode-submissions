# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        a = []
        def inorder(root):
            if root is None:
                return None
            inorder(root.left)
            a.append(root.val)
            inorder(root.right)
            return a
        b = inorder(root)
        return b[k-1]