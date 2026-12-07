class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        min_costs = [float('inf')] * n
        results = 0
        visited = set()
        min_costs[0] = 0

        while len(visited) < n:
            min_idx = 0
            min_cost = float('inf')
           
            for i in range(n):
                if i not in visited and min_costs[i] < min_cost:
                    min_idx = i
                    min_cost = min_costs[i]
            
            visited.add(min_idx)
            results += min_cost

            x1,y1=points[min_idx]
            for i in range(n):
                if i not in visited:
                    x2,y2 = points[i]
                    cost = abs(x1-x2)+abs(y1-y2)
                    if min_costs[i] > cost:
                        min_costs[i] = cost
            
        return results if len(visited) == n else -1
