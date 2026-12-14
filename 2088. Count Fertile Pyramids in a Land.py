class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        if m < 2 or n < 3:
            return 0

        def count(rows) -> int:
            dp = rows[0][:]
            ans = 0
            for r in range(1, m):
                row = rows[r]
                nxt = [0] * n
                nxt[0], nxt[-1] = row[0], row[-1]

                for c in range(1, n - 1):
                    if row[c]:
                        h = 1 + min(dp[c - 1], dp[c], dp[c + 1])
                        nxt[c] = h
                        if h > 1:
                            ans += h - 1

                dp = nxt

            return ans
        return count(grid) + count(grid[::-1])
