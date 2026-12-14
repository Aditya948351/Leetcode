class Solution(object):
    def countPyramids(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        m, n = len(grid), len(grid[0])
        total = 0
        dp = [row[:] for row in grid]
        
        for r in range(m - 2, -1, -1):
            for c in range(n):
                if dp[r][c] == 1:
                    left = dp[r + 1][c - 1] if c - 1 >= 0 else 0
                    mid = dp[r + 1][c]
                    right = dp[r + 1][c + 1] if c + 1 < n else 0
                    dp[r][c] = 1 + min(left, mid, right)
                    if dp[r][c] > 1:
                        total += dp[r][c] - 1

        inv = [row[:] for row in grid]
        for r in range(1, m):
            for c in range(n):
                if inv[r][c] == 1:
                    left = inv[r - 1][c - 1] if c - 1 >= 0 else 0
                    mid = inv[r - 1][c]
                    right = inv[r - 1][c + 1] if c + 1 < n else 0
                    inv[r][c] = 1 + min(left, mid, right)
                    if inv[r][c] > 1:
                        total += inv[r][c] - 1
        return total