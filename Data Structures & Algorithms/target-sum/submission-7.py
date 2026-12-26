class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        dp = [defaultdict(int) for _ in range(len(nums)+1)]
        dp[len(nums)][0] = 1  
        for i in range(len(nums)-1, -1, -1):
            for t, ways in dp[i+1].items():
                dp[i][t - nums[i]] += ways
                dp[i][t + nums[i]] += ways 
        return dp[0][target]
                


        