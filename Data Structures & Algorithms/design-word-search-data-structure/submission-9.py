class TrieNode:
    def __init__(self):
        self.children = [None]*26
        self.endOfWord = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        cur = self.root
        for c in word:
            i = ord(c) - ord('a')
            if cur.children[i]==None:
                cur.children[i] = TrieNode()
            cur = cur.children[i]
        cur.endOfWord = True
    def search(self, word: str) -> bool:
        def dfs(j, node):
            cur = node
            for i in range(j, len(word)):
                c = word[i]
                if c == '.':
                    for child in cur.children:
                        if child is not None:
                            if dfs(i+1, child):
                                return True
                    return False
                else:
                    index = ord(c) - ord('a')
                    if cur.children[index]==None:
                        return False
                    cur = cur.children[index]
            return cur.endOfWord 
        return dfs(0,self.root)
