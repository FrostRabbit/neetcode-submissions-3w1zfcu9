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
            if (i, j) in visited:
                continue
            visited.add((i,j))
            result = max(result, level)
            if i == n-1 and j == n-1: return result
            if check(i+1,j,n): heapq.heappush(h,(grid[i+1][j],i+1,j))
            if check(i,j+1,n): heapq.heappush(h,(grid[i][j+1],i,j+1))
            if check(i-1,j,n): heapq.heappush(h,(grid[i-1][j],i-1,j))
            if check(i,j-1,n): heapq.heappush(h,(grid[i][j-1],i,j-1))

        return result
