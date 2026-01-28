class Solution:
    def twoSum(self, nums):
        if not nums:
            return []

        l, r = 0, len(nums) - 1
        while l < r:
            curr_sum = nums[l] + nums[r]
            if curr_sum < target:
                l += 1
            elif curr_sum > target:
                r -= 1
            else:
                return [l + 1, r + 1]

        # Time Complexity: O(n)
        # Space Complexity: O(1)


if __name__ == "__main__":
    solution = Solution()

    nums = [2, 7, 11, 15]
    target = 9
    result = solution.twoSum(nums)
    assert result == [1, 2]
    print(result)
    print("Test Case Passed!")
