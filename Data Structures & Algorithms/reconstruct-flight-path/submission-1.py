class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        graph = defaultdict(list)

        for t in tickets:
            graph[t[0]].append(t[1])

        for g in graph:
            graph[g].sort(reverse=True)

        st = []
        st.append("JFK")
        res = []
        while st:
            cur = st[-1]
            if graph[cur]:
                st.append(graph[cur].pop())
            else:
                res.append(cur)
                st.pop()
        
        return res[::-1]