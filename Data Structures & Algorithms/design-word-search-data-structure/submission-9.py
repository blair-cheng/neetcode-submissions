class TrieNode:
    def __init__(self):
        self.children = {}
        self.isWord = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        node = self.root

        for w in word:
            if w not in node.children:
                node.children[w] = TrieNode()
            node = node.children[w]
        node.isWord = True
        

    def search(self, word: str) -> bool:
        def dfs(j,node):
            cur = node
            for i in range(j,len(word)):
                if word[i] == ".":
                    for child in cur.children.values():
                        if dfs(i+1, child):
                            return True
                    return False
                elif word[i] in cur.children:
                    cur = cur.children[word[i]]
                else:
                    return False
            return cur.isWord

        return dfs(0,self.root)

        
