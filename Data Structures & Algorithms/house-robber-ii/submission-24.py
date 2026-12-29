class Solution:
    def rob(self, nums: List[int]) -> int:
        def helper(houses):
            dp = [0] * (len(houses) + 2)
            for i in range(len(houses)-1, -1, -1):
                dp[i] = max(dp[i+2] + houses[i], dp[i + 1])
            return dp[0]


        return max(nums[0], helper(nums[1:]), helper(nums[:-1])) 