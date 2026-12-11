import heapq
class MedianFinder:

    def __init__(self):
        self.lower_half = []
        self.upper_half = []

    def addNum(self, num: int) -> None:
        # pick which half to add it to
        if not self.lower_half:
            heapq.heappush(self.lower_half, -1 * num)
        elif num > -1 * self.lower_half[0]:
            heapq.heappush(self.upper_half, num)
        else:
            heapq.heappush(self.lower_half, -1 * num)
        # rebalance halves
        if len(self.lower_half) > len(self.upper_half) + 1:
            heapq.heappush(self.upper_half, -1 * heapq.heappop(self.lower_half))
        elif len(self.upper_half) > len(self.lower_half):
            heapq.heappush(self.lower_half, -1 * heapq.heappop(self.upper_half))

    def findMedian(self) -> float:
        if (len(self.lower_half) + len(self.upper_half)) % 2 == 0:
            return (-1 * self.lower_half[0] + self.upper_half[0]) / 2
        return -1 * self.lower_half[0]