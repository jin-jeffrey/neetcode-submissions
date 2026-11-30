class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        results = []
        path = []
        current_sum = 0
        # duplicates can happen when numbers are repeated
        def backtrack(pos):
            nonlocal current_sum
            if current_sum > target:
                return
            if current_sum == target:
                results.append(path.copy())
                return

            for i in range(pos, len(candidates)):
                if i > pos and candidates[i] == candidates[i - 1]:
                    continue
                current_sum += candidates[i]
                path.append(candidates[i])
                backtrack(i + 1)
                current_sum -= candidates[i]
                path.pop()
        backtrack(0)
        return results