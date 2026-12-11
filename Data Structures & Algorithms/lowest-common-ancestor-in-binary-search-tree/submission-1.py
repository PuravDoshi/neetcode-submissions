# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    # def solve(self, root, p, q):
    #     if root is None:
    #         return root
    #     if root == p or root == q:
    #         return root
    #     left = self.lowestCommonAncestor(root.left, p, q)
    #     right = self.lowestCommonAncestor(root.right, p, q)
    #     if left is None and right is None:
    #         return None
    #     elif left is None:
    #         return right
    #     elif right is None:
    #         return left
    #     return root

    # def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
    #     return self.solve(root, p, q)

    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        current = root
        while True:
            if p.val < current.val and q.val < current.val:
                current = current.left
            elif p.val > current.val and q.val > current.val:
                current = current.right
            elif current == p:
                return p
            elif current == q:
                return q
            else:
                return current
