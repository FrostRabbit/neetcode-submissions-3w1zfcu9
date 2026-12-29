class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        q = deque()
        graph = defaultdict(set)

        indegree = defaultdict(int)
        res = []
        chars = set().union(*words)
        for i in range(len(words)-1):
            a,b = words[i], words[i+1]
            if len(a) > len(b) and a.startswith(b): return ""

            
            for k in range(min(len(a), len(b))):
                if a[k] != b[k]:
                    if b[k] not in graph[a[k]]:
                        graph[a[k]].add(b[k])
                        indegree[b[k]] += 1
                    break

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