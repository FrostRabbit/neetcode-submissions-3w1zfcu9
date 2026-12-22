class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList: return 0
        size = len(beginWord)
        q = deque()
        q.append(beginWord)
        wordList = set(wordList)
        res = 1
        clist = [chr(c) for c in range(ord('a'),ord('z')+1)]
        while q:
            n = len(q)
            for _ in range(n):
                cur = q.popleft()
                for i in range(size):
                    for t in clist:
                        tmp = cur[:i] + t + cur[i+1:]
                        if tmp in wordList:
                            if tmp == endWord: return res+1
                            q.append(tmp)
                            wordList.remove(tmp)
            res += 1
        return 0