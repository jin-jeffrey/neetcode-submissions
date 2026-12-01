class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        results = []
        path = []

        def findSubsets(pos):
            results.append(path.copy())

            for i in range(pos, len(nums)):
                if i > pos and nums[i] == nums[i-1]:
                    continue
                path.append(nums[i])
                print(path, i + 1)
                findSubsets(i + 1)
                path.pop()

        findSubsets(0)
        return results