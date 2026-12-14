# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        result = -1000
        def dfs(node):
            if not node: return 0
            nonlocal result
            l, r = 0, 0
            if node.left:
                l = dfs(node.left)
            if node.right:
                r = dfs(node.right)
            if l < 0: l = 0
            if r < 0: r = 0
            result = max(result, node.val+l+r) 
            return node.val + l if l > r else node.val + r
        dfs(root)
        return result