class Solution:
    def rob(self, nums: List[int]) -> int:
        def helper(houses):
            memo = {}
            def dp(i):
                if i in memo:
                    return memo[i]
                if i >= len(houses):
                    return 0
                memo[i] = max(houses[i] + dp(i+2), dp(i+1))
                return memo[i]
            return dp(0)
        return max(nums[0], helper(nums[1:]), helper(nums[:-1]))