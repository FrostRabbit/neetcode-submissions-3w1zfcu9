class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        path_len = defaultdict(int)
        m,n = len(matrix),len(matrix[0])
        res = 0
        def dfs(i,j):
            best = 0
            for x,y in ((1,0),(0,1),(-1,0),(0,-1)):
                if 0<=i+x<m and 0<=j+y<n and matrix[i+x][j+y] > matrix[i][j]:
                    if (i+x,j+y) not in path_len:
                        r = dfs(i+x,j+y)
                    else: r = path_len[(i+x,j+y)]
                    best = best if best > r else r
            path_len[(i,j)] = 1+best
            return 1+best

        for i in range(m):
            for j in range(n):
                r = 0
                if matrix[i][j] in path_len:
                    r = path_len[(i,j)]
                else: r = dfs(i,j)
                res = res if res > r else r

        return res