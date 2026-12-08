# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        if p.val > q.val: p, q = q, p
        cur = root
        while cur.val < p.val or cur.val > q.val:
            if cur.val < p.val: cur = cur.right
            else: cur = cur.left
        return cur