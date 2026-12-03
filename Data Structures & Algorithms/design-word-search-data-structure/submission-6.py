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
        def dfs(index, node):
            for i in range(index, len(word)):
                if word[i] not in node.children and word[i] != ".":
                    return False
                elif word[i] == ".":
                    for n in node.children:
                        if dfs(i+1, node.children[n]): return True
                    return False
                else:
                    node = node.children[word[i]]
            return node.end
        
        return dfs(0, self.root)