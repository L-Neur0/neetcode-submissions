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
                return 
            visited.add(node)

            for nei in adj[node]:
                dfs(nei, visited)

            return 

        for node in range(n):
            if node not in visited:
                dfs(node, visited)
                res += 1

        return res

# separate conuting and exploring. 
        
            
