# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        if not root: return 0
        def dfs(node,max_val):
            if not node: return 0
            new_max_val = max(max_val,node.val)
            l = dfs(node.left,new_max_val)
            r = dfs(node.right,new_max_val)
            return 1+l+r if node.val >= max_val else l+r
        return dfs(root, root.val)