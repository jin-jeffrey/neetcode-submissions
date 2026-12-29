class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        if not grid or not grid[0]:
            return 0

        rows, cols = len(grid), len(grid[0])
        largest = 0

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    continue

                grid[r][c] = 0
                stack = [r * cols + c]
                area = 0

                while stack:
                    pos = stack.pop()
                    row, col = divmod(pos, cols)
                    area += 1

                    if row > 0 and grid[row - 1][col]:
                        grid[row - 1][col] = 0
                        stack.append(pos - cols)
                    if row + 1 < rows and grid[row + 1][col]:
                        grid[row + 1][col] = 0
                        stack.append(pos + cols)
                    if col > 0 and grid[row][col - 1]:
                        grid[row][col - 1] = 0
                        stack.append(pos - 1)
                    if col + 1 < cols and grid[row][col + 1]:
                        grid[row][col + 1] = 0
                        stack.append(pos + 1)

                largest = max(largest, area)

        return largest