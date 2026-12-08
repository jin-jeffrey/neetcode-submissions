class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        results = []
        path = []

        def checkValidPlacement(row, col):
            # check column / diagonal
            for r in range(len(path)):
                if path[r][col] == "Q":
                    return False
                row_diff = row - r
                if col - row_diff >= 0 and path[r][col - row_diff] == "Q":
                    return False
                if col + row_diff < n and path[r][col + row_diff] == "Q":
                    return False
            return True

        def backtrack(row):
            if row == n:
                results.append(path.copy())
                return

            # loop through each position in the new row,
            # how to tell if its attacked by another queen?
            # can keep a set of coordinates dangerous
            # row doesn't matter cause we're moving to next row regardless
            # column can be denoted by (x,#)
            # diagonals need to be calculated going downwards only
            for i in range(n):
                
                if not checkValidPlacement(row, i):
                    continue

                # update level
                current_level = "." * i + "Q" + "." * (n-i-1)
                path.append(current_level)

                # backtrack
                backtrack(row+1)

                path.pop()
        backtrack(0)
        return results



            