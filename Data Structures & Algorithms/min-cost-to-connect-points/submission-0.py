class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        min_heap = []
        heapq.heapify(min_heap)
        n = len(points)
        results = 0
        visited = set()
        heapq.heappush(min_heap, (0,0))
        for _ in range(n):
            while min_heap:
                cost, idx = heapq.heappop(min_heap)
                node = points[idx]
                if idx in visited: continue
                else:
                    visited.add(idx)
                    results += cost
                    for index, p in enumerate(points):
                        if index not in visited:
                            heapq.heappush(min_heap, (abs(p[0]-node[0])+abs(p[1]-node[1]),index))
                    break
        print(len(visited))
        return results if len(visited) == n else -1
