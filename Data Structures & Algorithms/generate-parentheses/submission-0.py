class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        # start with an open parenthesis
        results = []
        path = []

        def backtrack(remaining, open_count):
            if remaining == 0:
                if open_count == 0:
                    str_path = "".join(path)
                    results.append(str_path)
                else:
                    path.append(")")
                    backtrack(remaining, open_count - 1)
                    path.pop()
                return
            
            if open_count == 0:
                path.append("(")
                backtrack(remaining - 1, 1)
                path.pop()
            else:
                # what options are there at every position
                # can open a new parenthesis since remaining is not 0
                # can close the most recent parenthesis
                for i in range(2):
                    if i == 0:
                        path.append("(")
                        backtrack(remaining - 1, open_count + 1)
                    else:
                        path.append(")")
                        backtrack(remaining, open_count - 1)
                    path.pop()
        backtrack(n, 0)
        return results