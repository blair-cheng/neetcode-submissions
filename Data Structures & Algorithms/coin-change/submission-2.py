class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        memo = {}
        def dp(a):
            if a == 0:
                return 0
            if a in memo:
                return memo[a]
            memo[a] = float("inf")
            for c in coins:
                if a - c >= 0:
                    memo[a] = min(memo[a], 1 + dp(a - c))

            return memo[a]

        return dp(amount) if dp(amount) != float("inf") else -1