# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        if not root: return 0
        st = []
        st.append((root,root.val))
        result = 0
        while st:
            node,max_val = st.pop()
            if node.val >= max_val:
                result += 1
                max_val = node.val
            if node.right:
                st.append((node.right,max_val))
            if node.left:
                st.append((node.left,max_val))
        return result
        
        # def dfs(node,max_val):
        #     if not node: return 0
        #     if node.val >= max_val:
        #         x = dfs(node.left,node.val) + dfs(node.right,node.val)
        #     else:
        #         x = dfs(node.left,max_val) + dfs(node.right,max_val)
        #     return 1+x if node.val >= max_val else x
        # return dfs(root, root.val)