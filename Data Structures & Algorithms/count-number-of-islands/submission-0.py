class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        count = 0
        max_m = len(grid)
        max_n = len(grid[0])

        def searchIslands(m, n):
            if m >= max_m or n >= max_n or m < 0 or n < 0 or grid[m][n] == "0":
                return

            # continue searching
            grid[m][n] = "0"
            possibilities = [(-1, 0), (0, -1), (1, 0), (0, 1)]
            for i in range(len(possibilities)):
                dx, dy = possibilities[i]
                searchIslands(m + dx, n + dy)

        for i in range(max_m):
            for j in range(max_n):
                if grid[i][j] == "1":
                    count += 1
                    searchIslands(i, j)

        return count