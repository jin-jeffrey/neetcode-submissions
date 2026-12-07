class Solution:
    def partition(self, s: str) -> List[List[str]]:
        results = []

        def is_palindrome(path):
            for i in range(len(path) // 2):
                if path[i] != path[-i - 1]:
                    return False
            return True

        def backtrack(pos, path, palindromes):
            # when pos == len(s), we want to check if the final path is a palindrome
            # if it is, add it to palindromes and add palindromes to results
            # if its not, return
            # check if palindrome
            if pos == len(s):
                if not path:  # Handles s == ""
                    results.append(palindromes.copy())
                elif is_palindrome(path):
                    results.append(palindromes + ["".join(path)])
                return
            # we have to use the entire string s, so the backtracking isn't to include a letter in the
            # path or not, its to use the current palindrome or not
            if path and is_palindrome(path):
                palindromes.append("".join(path))
                backtrack(pos, [], palindromes)
                palindromes.pop()
            path.append(s[pos])
            backtrack(pos + 1, path, palindromes)
            path.pop()

        backtrack(0, [], [])
        return results