class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        dp = {}
        rows = len(matrix)
        cols = len(matrix[0])

        def dfs(r,c):
            res = 1
            if (r,c) in dp:
                return dp[(r,c)]
            neighbors = [(r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)]
            for nr, nc in neighbors:
                if 0 <= nr < rows and 0 <= nc < cols and matrix[nr][nc] > matrix[r][c]:
                    res = max(res, 1 + dfs(nr,nc))
            dp[(r,c)] = res
            return res

        return max(dfs(r,c) for r in range(rows) for c in range(cols))


            
        
        