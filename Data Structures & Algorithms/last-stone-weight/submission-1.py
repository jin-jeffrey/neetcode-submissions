import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones = [-x for x in stones]

        heapq.heapify(stones)
        while len(stones) > 1:
            stone_1 = heapq.heappop(stones)
            stone_2 = heapq.heappop(stones)
            remaining = -1 * (stone_1 - stone_2)
            heapq.heappush(stones, -1 * remaining)

        return -1 * stones[0]