class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result = []
        path = []
        current_sum = 0
        # every iteration:
        # add each number to the path
        # check if this path leads to a solution
        # remove number from the path
        # avoid going backwards, ie we can add the same number to see if it works
        # but once we move on to new number, don't scan backwards again
        def backtrack(min_pos):
            nonlocal current_sum
            if current_sum > target:
                return
            
            if current_sum == target:
                result.append(path.copy())

            for i in range(min_pos, len(nums)):
                path.append(nums[i])
                current_sum += nums[i]
                backtrack(i)
                current_sum -= nums[i]
                path.pop()
        backtrack(0)
        return result