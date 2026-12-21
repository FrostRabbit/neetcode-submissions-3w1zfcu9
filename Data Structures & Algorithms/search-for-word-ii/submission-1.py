class PrefixNode:
    def __init__(self):
        self.children = {}
        self.end = None
class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        root = PrefixNode()
        res = []
        for word in words:
            cur = root
            for w in word:
                if w not in cur.children:
                    cur.children[w] = PrefixNode()
                cur = cur.children[w]
            cur.end = word
        
        m, n = len(board), len(board[0])
        def dfs(r, c, node):
            if  not (0 <= r < m) or not (0 <= c < n) \
            or board[r][c] == "#" or board[r][c] not in node.children: return

            val = board[r][c]
            if node.children[val].end:
                res.append(node.children[val].end)
                node.children[val].end = None
            next_node = node.children[val]
            board[r][c] = "#"

            dfs(r+1, c, next_node) 
            dfs(r, c+1, next_node)
            dfs(r-1, c, next_node)
            dfs(r, c-1, next_node)

            board[r][c] = val

            if not next_node.children: del node.children[val]

        for i in range(m):
            for j in range(n):
                dfs(i,j,root)
        return res