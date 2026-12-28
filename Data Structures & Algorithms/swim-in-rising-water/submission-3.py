class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        h = []
        visited = set()
        heapq.heappush(h,(grid[0][0],0,0))
        n = len(grid)
        result = 0
        def check(i,j,n):
            if i < 0 or j < 0 or i >=n or j >=n or (i,j) in visited: return False
            return True
        while h:
            cur = heapq.heappop(h)
            level,i,j = cur
            result = level if result < level else result
            if i == n-1 and j == n-1: return result
            for ni, nj in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
                if 0 <= ni < n and 0 <= nj < n and (ni, nj) not in visited:
                    visited.add((ni, nj))
                    heapq.heappush(h, (grid[ni][nj], ni, nj))

        return result
