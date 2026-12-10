# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        m = {}
        n=len(preorder)

        for i in range(n):
            m[inorder[i]] = i

        def build(pre, ino):
            pst, ped = pre
            ist, ied = ino
            if pst>=ped : return None
            
            mid = m[preorder[pst]]
            left_size = mid - ist
            right_size = ied - mid

            left_root = pst+1
            right_root = pst+left_size+1

            root = TreeNode(preorder[pst])

            root.left = build((left_root, left_root+left_size), (ist,mid-1))
            root.right = build((right_root, ped),(mid+1,ied))
            return root
        return build((0,n),(0,n))
