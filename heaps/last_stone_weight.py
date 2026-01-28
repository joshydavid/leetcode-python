import heapq

class Solution:
    def lastStoneWeight(self, stones):
        stones = [-stone for stone in stones]
        heapq.heapify(stones)

        while len(stones) > 1:
            y, x = -heapq.heappop(stones), -heapq.heappop(stones)

            if x != y:
                heapq.heappush(stones, -(y - x))

        return -heapq.heappop(stones) if stones else 0

        # Time Complexity: O(n log n)
        # Space Complexity: O(1)
