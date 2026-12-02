class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp = [[0 for _ in range(n+1)] for _ in range(m+1)]
        dp[m-1][n] = 1

        # 2 for loop from the bottom 
        for r in range(m-1, -1, -1):
            for c in range(n-1, -1, -1):
                # print(r, c)
                dp[r][c] = dp[r][c+1] + dp[r+1][c]
                print(dp[r][c])
        
        return dp[0][0]