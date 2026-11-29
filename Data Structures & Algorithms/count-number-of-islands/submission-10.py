class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        visited = set() 
        ROWS, COLS = len(grid), len(grid[0])
        res = 0
        directions = (-1, 0), (1, 0), (0, -1), (0, 1)

        def dfs(r, c):
            # if r < 0 or c < 0 or r >=ROWS or c >= COLS:
            #     return
            if grid[r][c] == '0':
                return 
            visited.add((r, c))
            for dr, dc in directions:
                nr, nc = r + dr, c + dc 
                if (nr >= 0 and nc >=0 and nr < ROWS and nc < COLS and 
                (nr, nc) not in visited and grid[nr][nc] == '1'):
                    dfs(nr, nc)

                
        for r in range(0,  ROWS):
            for c in range(0, COLS):
                if grid[r][c] == '1' and ((r, c) not in visited):
                    dfs(r, c)
                    res +=1 

        return res 


