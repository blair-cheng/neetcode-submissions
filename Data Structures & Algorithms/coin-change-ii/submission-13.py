class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        dp = [[0] * (amount+1) for _ in range(len(coins)+1)] # dp(i,a)
        dp[len(coins)][0] = 1
        for i in range(len(coins)-1,-1,-1):
            for a in range(amount+1):
                if a == 0:
                    dp[i][a] = 1
                elif a < coins[i] :
                    dp[i][a] = dp[i+1][a]
                elif a - coins[i]>=0:
                    dp[i][a] = dp[i+1][a] + dp[i][a-coins[i]]

        return dp[0][amount]
        