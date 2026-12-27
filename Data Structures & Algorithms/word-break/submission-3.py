class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        memo = {}
        n = len(s)
        def dp(i): # can s[i:] workbreak
            if i in memo:
                return memo[i]
            if i == n:
                return True
            memo[i] = False
            for w in wordDict:
                if s[i:i+len(w)] == w and dp(i+len(w)):
                    memo[i] = True
            return memo[i]
                
        return dp(0)