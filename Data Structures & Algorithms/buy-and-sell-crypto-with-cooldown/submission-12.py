class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        dp = [[0]* 2 for _ in range(len(prices)+1)] # dp[i][h] trade from dayi,
        dp[len(prices)-1][1] = prices[-1]
        for i in range(len(prices)-1,-1,-1):
            for h in range(2):
                if h == 0:
                    dp[i-1][h] = max(dp[i][1]-prices[i-1],dp[i][0])
                elif h == 1:
                    dp[i-1][h] = max(prices[i-1] + dp[i+1][0],dp[i][1])

        return dp[0][0]