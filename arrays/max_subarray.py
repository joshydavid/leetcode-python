class Solution:
    def max_subarray(self, nums):
        largest_sum = float("-inf")
        total = 0

        for num in nums:
            total += num
            largest_sum = max(largest_sum, total)

            if total < 0:
                total = 0

        return largest_sum

        # Time Complexity: O(n)
        # Space Complexity: O(1)


if __name__ == "__main__":
    solution = Solution()

    arr = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
    result = solution.max_subarray(arr)
    assert result == 6
    print("Test Case Passed!")
    print(result)
