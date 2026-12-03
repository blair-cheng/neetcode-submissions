class TrieNode:
    def __init__(self):
        self.children = {}
        self.isWord = False

    def addWord(self, word):
        node = self
        for w in word:
            if w not in node.children:
                node.children[w] = TrieNode()
            node = node.children[w]
        node.isWord = True

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        visit = set()
        res = set()
        rows = len(board)
        cols = len(board[0])
        root = TrieNode()
        for word in words:
            root.addWord(word)
        
        def dfs(r,c,node,word):
            if (r<0 or c < 0 or r ==rows or c == cols or (r,c) in visit or board[r][c] not in node.children ):
                return 
            visit.add((r,c))
            node = node.children[board[r][c]]
            word += board[r][c]
            if node.isWord:
                res.add(word)
            discover = ((r+1,c),(r-1,c),(r,c+1),(r,c-1))
            for dr, dc in discover:
                dfs(dr,dc,node,word)
            visit.remove((r,c))
        
        for r in range(rows):
            for c in range(cols):
                dfs(r,c,root,"")
        return list(res)



