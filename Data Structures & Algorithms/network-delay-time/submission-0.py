class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        graph = defaultdict(list)
        for u, v, t in times:
            graph[u].append((v, t))
        
        visited = set()
        min_heap = []
        heapq.heappush(min_heap, (0, k))
        results = 0
        min_time = {}
        min_time[k] = 0
        while min_heap:
            curtime, node = heapq.heappop(min_heap)
            if node in visited: continue
            visited.add(node)
            results = max(results, curtime)
            for nei, new_time  in graph[node]:
                if nei in min_time:
                    if curtime + new_time < min_time[nei]:
                        min_time[nei] = curtime + new_time
                        heapq.heappush(min_heap, (min_time[nei], nei))
                else:
                    min_time[nei] = curtime + new_time
                    heapq.heappush(min_heap, (min_time[nei], nei))
        
        return results if len(visited) == n else -1