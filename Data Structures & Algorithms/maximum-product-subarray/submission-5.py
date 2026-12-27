class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [[0,0] for _ in range(n)]
        dp[n - 1] = [nums[n-1],nums[n-1]]
        for i in range(n-2, -1, -1):
            a = nums[i] * dp[i + 1][0]
            b = nums[i] * dp[i + 1][1]
            dp[i][0] = max(nums[i], a, b)
            dp[i][1] = min(nums[i], a, b)
        return max(dp[i][0] for i in range(n))