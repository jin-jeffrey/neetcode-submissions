import heapq
from collections import Counter, deque

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        # Negative counts make heapq act as a max heap.
        available = [-count for count in Counter(tasks).values()]
        heapq.heapify(available)

        # Entries are (negative remaining count, next available time).
        cooling = deque()
        time = 0

        while available or cooling:
            while cooling and cooling[0][1] <= time:
                count, _ = cooling.popleft()
                heapq.heappush(available, count)

            if not available:
                # Skip idle time until a task comes off cooldown.
                time = cooling[0][1]
                continue

            count = heapq.heappop(available) + 1  # one occurrence used
            if count < 0:
                cooling.append((count, time + n + 1))

            time += 1

        return time