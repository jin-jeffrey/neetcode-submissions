class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        max_rows = len(board)
        max_cols = len(board[0])
        possibilities = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        def backtrack(row, col, pos):
            if pos == len(word):
                return True
            if row == max_rows or row < 0 or col == max_cols or col < 0:
                return False
            if board[row][col] != word[pos]:
                return False
            board[row][col] = "*"
            for dx, dy in possibilities:
                if backtrack(row + dx, col + dy, pos + 1):
                    return True
            board[row][col] = word[pos]

        for m in range(max_rows):
            for n in range(max_cols):
                if backtrack(m, n, 0):
                    return True
        return False