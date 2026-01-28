class Solution:
    def findMaxConsecutiveOnes(self, nums):
        if not nums:
            return 0

        max_ones = 0
        l = 0

        for r in range(len(nums)):
            if nums[r] == 1:
                curr_len = (r - l) + 1
                max_ones = max(max_ones, curr_len)
            else:
                l = r + 1

        return max_ones

        # Time Complexity: O(n)
        # Space Complexity: O(1)
