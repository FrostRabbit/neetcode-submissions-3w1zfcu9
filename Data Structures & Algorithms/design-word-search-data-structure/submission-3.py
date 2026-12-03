from collections import deque
class node:
    def __init__(self):
        self.end = False
        self.children = {}
class WordDictionary:

    def __init__(self):
        self.root = node()
        self.depth = 0

    def addWord(self, word: str) -> None:
        cur = self.root
        for w in word:
            if w not in cur.children:
                cur.children[w] = node()
            cur = cur.children[w]
        self.depth = max(self.depth, len(word))
        cur.end = True

    def search(self, word: str) -> bool:
        if self.depth < len(word): return False
        cur = self.root
        q = deque()
        q.append(cur)
        level_size = 1
        for w in word:
            level_size = len(q)
            if level_size == 0: return False
            for _ in range(level_size):
                cur = q.popleft()
                if w not in cur.children and w != ".":
                   continue
                elif w == ".":
                    for c in cur.children:
                        q.append(cur.children[c])
                else:
                    q.append(cur.children[w])
        for i in q:
            if i.end == True: return True
        return False