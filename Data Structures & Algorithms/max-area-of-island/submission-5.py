class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        res = 0
        rows = len(grid)
        cols = len(grid[0])
        visit = set()
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1 and (r,c) not in visit:
                    visit.add((r,c))
                    q = deque([(r,c)])
                    temp = 0
                    while q:
                        cr, cc = q.popleft()
                        temp += 1
                        for dr, dc in ((cr+1,cc),(cr-1,cc),(cr,cc+1),(cr,cc-1)):
                            if 0<=dr < rows and 0<= dc < cols and grid[dr][dc] == 1 and (dr,dc) not in visit:
                                visit.add((dr,dc))
                                q.append((dr,dc))
                    res = max(res, temp)
        return res
                    