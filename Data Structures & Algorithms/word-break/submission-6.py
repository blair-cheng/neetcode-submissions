class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        memo = {}
        n = len(s)
        def dp(i):
            if i in memo:
                return memo[i]
            if i >= n:
                return True
            memo[i] = False
            for word in wordDict:
                if s[i:i+len(word)] == word and dp(i+len(word)):
                    memo[i] = True
            return memo[i]
        return dp(0)