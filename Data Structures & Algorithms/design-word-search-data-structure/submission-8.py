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
            for i in range(j,len(word)):
                w = word[i]
                if w == ".":
                    for ch in node.children.values():
                        if dfs(i+1,ch):
                            return True 
                    return False
                else:
                    if w not in node.children:
                        return False
                    node = node.children[w]
            return node.isWord
        return dfs(0,self.root) 
                    


            
        
        
