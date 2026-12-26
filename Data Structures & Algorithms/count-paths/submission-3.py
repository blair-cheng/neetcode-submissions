class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        memo = {}
        def dp(i,j):
            if (i,j) in memo:
                return memo[(i,j)]
            if i == m-1 or j == n-1:
                return 1
            memo[(i,j)] = dp(i,j+1) + dp(i+1,j)
            return memo[(i,j)]
        return dp(0,0)
            
