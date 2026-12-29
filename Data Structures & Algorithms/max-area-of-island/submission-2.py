class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        if not grid or not grid[0]:
            return 0

        max_area = 0
        max_m = len(grid)
        max_n = len(grid[0])

        def findMaxArea(m, n):
            if m >= max_m or n >= max_n or m < 0 or n < 0 or grid[m][n] == 0:
                return 0
            
            grid[m][n] = 0
            possibilities = [(-1, 0), (0, -1), (1, 0), (0, 1)]

            area = 1
            for i in range(len(possibilities)):
                dx, dy = possibilities[i]
                area += findMaxArea(m + dx, n + dy)
            return area
        
        for i in range(max_m):
            for j in range(max_n):
                if grid[i][j] == 1:
                    max_area = max(findMaxArea(i, j), max_area)
        
        return max_area