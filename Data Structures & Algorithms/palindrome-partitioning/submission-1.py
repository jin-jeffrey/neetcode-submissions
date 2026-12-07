class Solution:
    def partition(self, s: str) -> List[List[str]]:
        results = []

        def is_palindrome(path):
            for i in range(len(path) // 2):
                if path[i] != path[-i - 1]:
                    return False
            return True

        def backtrack(pos, path, palindromes):
            if pos == len(s):
                if not path:  # Handles s == ""
                    results.append(palindromes.copy())
                elif is_palindrome(path):
                    results.append(palindromes + ["".join(path)])
                return

            # Try ending a partition here, if path is a palindrome.
            if path and is_palindrome(path):
                palindromes.append("".join(path))
                backtrack(pos, [], palindromes)
                palindromes.pop()

            # Try making the current candidate longer.
            path.append(s[pos])
            backtrack(pos + 1, path, palindromes)
            path.pop()

        backtrack(0, [], [])
        return results