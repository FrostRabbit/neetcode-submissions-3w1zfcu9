class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        q = deque()
        graph = defaultdict(set)

        indegree = defaultdict(int)
        res = []
        chars = set().union(*words)
        for i in range(len(words)-1):
            a,b = words[i], words[i+1]
            na, nb = len(a), len(b)
            if na > nb:
                if b == a[:nb]: return ""
                na,nb = nb,na
            
            k = 0
            while k< na and  a[k] == b[k]:
                k += 1

            if k< na and b[k] not in graph[a[k]]:
                graph[a[k]].add(b[k])
                indegree[b[k]] += 1

        for node in chars:
            if node not in indegree:
                q.append(node)

        
        while q:
            cur = q.popleft()
            res.append(cur)
            for child in graph[cur]:
                indegree[child] -= 1
                if indegree[child] == 0: q.append(child)
        
        if len(res) < len(chars): return ""
        return "".join(res)