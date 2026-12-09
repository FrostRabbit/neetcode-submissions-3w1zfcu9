# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:

        st = []
        st.append((root,float('-inf'),float('inf')))
        while st:
            cur, low, high = st.pop()
            if not low < cur.val < high: return False
            if cur.left:
                st.append((cur.left, low, cur.val))
            if cur.right:
                st.append((cur.right, cur.val, high))
        return True