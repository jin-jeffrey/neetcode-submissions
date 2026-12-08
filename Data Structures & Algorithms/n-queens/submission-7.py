class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        results = []
        path = []

        cols = set()
        diagonals_down = set()  # row - col
        diagonals_up = set()    # row + col

        def checkValidPlacement(row, col):
            return (
                col not in cols
                and row - col not in diagonals_down
                and row + col not in diagonals_up
            )

        def backtrack(row):
            if row == n:
                results.append(path.copy())
                return

            for col in range(n):
                if not checkValidPlacement(row, col):
                    continue

                path.append("." * col + "Q" + "." * (n - col - 1))
                cols.add(col)
                diagonals_down.add(row - col)
                diagonals_up.add(row + col)

                backtrack(row + 1)

                path.pop()
                cols.remove(col)
                diagonals_down.remove(row - col)
                diagonals_up.remove(row + col)

        backtrack(0)
        return results