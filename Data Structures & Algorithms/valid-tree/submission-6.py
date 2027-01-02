class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) != n-1:
            return False
        adj = [[]for _ in range(n)]
        visit = set()

        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)

        def dfs(cur, pre):
            if cur in visit:
                return False
            visit.add(cur)
            for nei in adj[cur]:
                if nei == pre:
                    continue
                dfs(nei,cur)

            return True
        return dfs(0, -1) and len(visit) == n 