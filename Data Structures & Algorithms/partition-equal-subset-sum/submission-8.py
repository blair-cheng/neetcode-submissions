class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums) % 2 == 0:
            half = sum(nums)//2
        else:
            return False

        dp = [[False]*(half+1) for _ in range(len(nums)+1)]
        for i in range(len(nums)-1, -1, -1):
            for j in range(half, -1, -1):
                if j == 0:
                    dp[i][j] = True
                else:
                    dp[i][j] = dp[i+1][j]
                if j - nums[i] >= 0:
                    dp[i][j] =  dp[i+1][j] or dp[i+1][j - nums[i]]
        return dp[0][sum(nums)//2]
        
