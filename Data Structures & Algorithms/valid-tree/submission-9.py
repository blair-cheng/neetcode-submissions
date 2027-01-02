class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        q = deque([(0, -1)])

        visit = {0}
        while q:
            node, prev = q.popleft()
            for nei in adj[node]:
                if nei == prev:
                    continue
                if nei in visit:
                    return False
                q.append((nei,node))
                visit.add(nei)
        return len(visit) == n