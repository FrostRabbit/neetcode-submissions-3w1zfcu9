class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        rank = [1] * (len(edges)+1)
        par = [i for i in range(len(edges)+1)]
        def find(c):
            p = par[c]
            while p != par[p]:
                par[p] = par[par[p]]
                p = par[p]
            return p
        def union(c1,c2):
            p1, p2 = find(c1), find(c2)
            if p1==p2: return False
            if rank[p1] > rank[p2]:
                par[p2] = p1
                rank[p1] += rank[p2]
            if rank[p1] <= rank[p2]:
                par[p1] = p2
                rank[p2] += rank[p1]
            return True
        
        for edge in edges:
            if not union(edge[0], edge[1]):
                return edge
        return []