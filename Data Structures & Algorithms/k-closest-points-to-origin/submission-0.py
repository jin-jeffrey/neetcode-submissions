import heapq

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        min_heap = []

        for x, y in points:
            distance = (x**2 + y**2)**0.5
            heapq.heappush(min_heap, (distance, [x,y]))

        result = []
        for i in range(k):
            result.append(heapq.heappop(min_heap)[1])
        
        return result