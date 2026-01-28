import heapq


class Solution:
    def kClosest(self, points, k):
        if not points:
            return []

        def get_distance(x, y):
            return (x**2) + (y**2)

        heap = []  # (-distance, x, y)

        for x, y in points:
            distance = -get_distance(x, y)  # largest

            if len(heap) < k:
                heapq.heappush(heap, (distance, x, y))
            elif distance > heap[0][0]:
                heapq.heappushpop(heap, (distance, x, y))

        return [[x, y] for _, x, y in heap]


if __name__ == "__main__":
    solution = Solution()
    points = [[1, 3], [-2, 2]]
    k = 1
    result = solution.kClosest(points, k)
    assert result == [[-2, 2]]
    print(result)
    print("Test Cased 1 Passed!")
