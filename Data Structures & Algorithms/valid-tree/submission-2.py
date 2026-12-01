class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # 2 things has to be true: 1. No cycle, 2. all nodes connected
        # the graph is undirected, and i need to distinguish: I see node before sinec my parents, or i see node before and not my parent. 
        visited = set() 
        adj = {x: [] for x in range(n)}

        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)


        def dfs(node, parent, visited):
            visited.add(node)

            for nei in adj[node]:
                if nei == parent: 
                    continue 
                elif nei in visited: 
                    return False 
                else: 
                    if dfs(nei, node, visited) == False: 
                        return False
            return True 

        return dfs(0, -1, visited) and len(visited) == n