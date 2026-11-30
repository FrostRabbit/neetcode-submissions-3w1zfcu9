class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        hash_map = defaultdict(list)
        visited = set()
        result = []
        def dfs(start,end):
            if start == end: return True
            visited.add(start)
            for p in hash_map[start]:
                if p == end: return True
                if p not in visited:
                    if dfs(p, end): return True
            return False
        for edge in edges:
            if dfs(edge[0], edge[1]): result = edge
            hash_map[edge[0]].append(edge[1])
            hash_map[edge[1]].append(edge[0])
            visited = set()
        return result
