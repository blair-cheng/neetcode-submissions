class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        half = sum(nums)//2
        if sum(nums)%2 !=0:
            return False

        memo = {}
        def dp(i,h):
            if h == 0:
                return  True
            if i >= len(nums)-1:
                return False
            if (i,h) in memo:
                return memo[(i,h)]
            memo[(i,h)] = dp(i+1,h)
            if h - nums[i] >= 0:
                memo[(i,h)] = memo[(i,h)] or dp(i+1,h-nums[i])
            return memo[(i,h)]
        
        return dp(0,half)