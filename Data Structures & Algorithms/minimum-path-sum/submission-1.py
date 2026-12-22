class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        m = len(grid) - 1
        n = len(grid[0]) - 1
        dp = {(m, n): grid[m][n]}
        def dfs(i, j):
            nonlocal m, n
            if (i, j) in dp:
                return dp[(i, j)]
            if i == m + 1 or j == n + 1:
                return math.inf
            val = min(dfs(i + 1, j), dfs(i, j + 1))
            dp[(i, j)] = val + grid[i][j]
            return dp[(i, j)]
        return dfs(0, 0)