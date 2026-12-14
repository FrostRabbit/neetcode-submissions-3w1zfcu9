# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        if not root: return ""
        dq = deque()
        result = []
        dq.append(root)
        result.append(str(root.val))
        while dq:
            n = len(dq)
            for _ in range(n):
                cur = dq.popleft()
                if cur.left:
                    result.append(str(cur.left.val))
                    dq.append(cur.left)
                else:
                    result.append("N")
                if cur.right:
                    result.append(str(cur.right.val))
                    dq.append(cur.right)
                else:
                    result.append("N")
        return ",".join(result)
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        if data == "": return None
        d = data.split(",")
        root = TreeNode(int(d[0]))
        parent = deque()
        parent.append(root)
        cnt = 1
        n = len(d)
        while parent:
            l = len(parent)
            for _ in range(l):
                cur = parent.popleft()
                if d[cnt] != "N":
                    cur.left = TreeNode(int(d[cnt]))
                    parent.append(cur.left)
                else: cur.left = None
                cnt+=1
                if d[cnt] != "N":
                    cur.right = TreeNode(int(d[cnt]))
                    parent.append(cur.right)
                else: cur.right = None
                cnt += 1
        return root


