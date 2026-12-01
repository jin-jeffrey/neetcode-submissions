class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        results = []
        path = []

        def findPermutations(remaining):
            if not remaining:
                results.append(path.copy())
            
            for i in range(len(remaining)):
                first_half = remaining[0:i]
                second_half = remaining[i+1:len(remaining)] if i+1 < len(remaining) else []
                path.append(remaining[i])
                first_half.extend(second_half)
                findPermutations(first_half)
                path.pop()
        
        findPermutations(nums)
        return results