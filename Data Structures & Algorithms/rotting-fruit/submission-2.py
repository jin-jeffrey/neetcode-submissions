from collections import deque

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        if not grid or not grid[0]:
            return 0
        
        rows = len(grid)
        cols = len(grid[0])
        queue = deque()
        time = 0
        fresh_count = 0
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 2:
                    queue.append((i, j))
                if grid[i][j] == 1:
                    fresh_count += 1

        directions = [(-1, 0), (0, -1), (1, 0), (0, 1)]
        while queue:
            next_minute_queue = deque()
            while queue:
                x, y = queue.popleft()
                
                for dx, dy in directions:
                    r, c = x + dx, y + dy
                    if 0 <= r < rows and 0 <= c < cols and grid[r][c] == 1:
                        grid[r][c] = 2
                        fresh_count -= 1
                        next_minute_queue.append((r, c))
            if next_minute_queue:
                time += 1
                queue = next_minute_queue
        
        for a in range(rows):
            for b in range(cols):
                if grid[a][b] == 1:
                    return -1
        return time