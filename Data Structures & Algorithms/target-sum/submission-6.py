class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        n = len(nums)
        dp = [defaultdict(int) for _ in range(n + 1)]
        dp[n][0] = 1 # dp[i][t] 
        for i in range(n-1, -1, -1):
            for t, ways in dp[i+1].items():
                dp[i][t+nums[i]] += ways
                dp[i][t-nums[i]] += ways
        return dp[0][target]


        