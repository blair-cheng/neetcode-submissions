class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        dp = {}
        sl = len(s)
        pl = len(p)

        def dfs(i,j):
            if (i,j) in dp:
                return dp[(i,j)] 
            if i == sl and j == pl:
                return True

            if j == pl:
                return False
            match = i < sl and (s[i] == p[j] or p[j] == ".")
            if j + 1 < pl and p[j+1] == "*":
                dp[(i,j)] = dfs(i,j+2) or (match and dfs(i+1,j))
            else:
                dp[(i,j)] = match and dfs(i+1,j+1)
            return dp[(i,j)]

        return dfs(0,0)