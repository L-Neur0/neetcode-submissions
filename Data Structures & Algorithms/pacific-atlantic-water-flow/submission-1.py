class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        pacific, atlantic = set(), set()
        ROWS, COLS = len(heights), len(heights[0])
        res = []
        directions = (0, 1), (0, -1), (-1, 0), (1, 0)

        def dfs(r, c, visit, prevHeight):
            if (r,c) in visit or r < 0 or r > (ROWS-1) or c < 0 or c > (COLS - 1) or heights[r][c] < prevHeight:
                return 
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                visit.add((r, c))
                dfs(nr, nc, visit, heights[r][c])

        for c in range(COLS):
            dfs(0, c, pacific, heights[0][c])
            dfs(ROWS - 1, c, atlantic, heights[ROWS - 1][c])
        for r in range(ROWS):
            dfs(r, 0, pacific, heights[r][0])
            dfs(r, COLS - 1, atlantic, heights[r][COLS - 1])

        for r in range(ROWS):
            for c in range(COLS): 
                if (r, c) in atlantic and (r, c) in pacific:
                    res.append([r, c])


        return res

