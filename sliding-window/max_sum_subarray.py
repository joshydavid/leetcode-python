class Solution:
    def findMaxSum(self, nums, k):
        if not nums or k > len(nums):
            return 0

        curr_win_sum = sum(nums[:k])  # O(k)
        max_sum = curr_win_sum

        for i in range(k, len(nums)):  # O(n - k)
            curr_win_sum = curr_win_sum - nums[i - k] + nums[i]
            max_sum = max(max_sum, curr_win_sum)

        return max_sum

        # Time Complexity: O(k + n - k) -> O(n)
        # Space Complexity: O(1)


if __name__ == "__main__":
    solution = Solution()

    nums = [2, 1, 5, 1, 3, 2]
    k = 3
    result = solution.findMaxSum(nums, k)
    assert result == 9
    print(result)
    print("Test Case Passed!")
