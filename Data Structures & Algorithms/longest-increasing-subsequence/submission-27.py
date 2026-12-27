class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        memo = {}

        def dp(i):
            if i in memo:
                return memo[i]
            res = 1
            for j in range(i+1,len(nums)):
                if nums[i] < nums[j]:
                    res = max(res,1 + dp(j))
            memo[i] = res
            return res


        return max(dp(i) for i in range(len(nums)))

        