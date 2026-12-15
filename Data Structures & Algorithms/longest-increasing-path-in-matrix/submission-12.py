class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        dp = {}
        rows, cols =  len(matrix), len(matrix[0])
        def dfs(r,c):
            res = 1
            if (r,c) in dp:
                return dp[(r,c)]

            neighbors = ((r+1,c), (r-1,c), (r,c+1), (r, c-1))
            for dr, dc in neighbors:
                if 0<=dr<rows and  0<=dc<cols and matrix[dr][dc] > matrix[r][c]:
                    res = max(res, 1 + dfs(dr,dc))
            dp[(r,c)] = res
            return res
        return max(dfs(r, c) for r in range(rows) for c in range(cols))



            
        
        