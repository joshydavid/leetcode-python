import heapq


class Solution:
    def topKFrequent(self, nums, k):
        if not nums:
            return []

        freq = {}

        for num in nums:
            freq[num] = freq.get(num, 0) + 1

        """
        1 : 3
        2 : 2
        3 : 1
        """

        heap = []

        for num, count in freq.items():
            if len(heap) < k:
                heapq.heappush(heap, (count, num))
            elif count > heap[0][0]:
                """
                there is a number that is larger than the
                smallest number in the heap
                """
                heapq.heappushpop(heap, (count, num))

        result = [num for _, num in heap]
        return result

        # Time Complexity: O(n log k)
        # Space Complexity: O(n)


if __name__ == "__main__":
    solution = Solution()

    nums = [1, 1, 1, 2, 2, 3]
    k = 2
    result = solution.topKFrequent(nums, k)
    assert set(result) == {1, 2}
    print(result)
    print("Test Case 1 Passed!")
