class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        res = 0
        adj = {x: [] for x in range(n)}
        visited = set()

        for a, b in edges:
            adj[a].append(b) 
            adj[b].append(a)


        def dfs(node, visited):
            if node in visited:
                return 0
            visited.add(node)

            for nei in adj[node]:
                dfs(nei, visited)

            return 1

        for node in range(n):
            res += dfs(node, visited)

        return res


        
            
