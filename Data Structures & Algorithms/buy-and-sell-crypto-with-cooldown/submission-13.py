class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        res = 0
        memo = {}
        def dp(i,h):
            if (i,h) in memo:
                return memo[(i,h)]
            if i >= len(prices):
                memo[(i,h)] = 0
            elif h == 0:
                memo[(i,h)] = max(dp(i+1,0), dp(i+1,1)-prices[i])
            elif h == 1:
                memo[(i,h)] = max(dp(i+2,0)+prices[i], dp(i+1,1))
            return memo[(i,h)]
        return dp(0,0)
