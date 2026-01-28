class Solution:
    def longestOnes(self, nums, k):
        if not nums:
            return 0

        max_ones = 0
        count_zeroes = 0
        l = 0

        for r in range(len(nums)):
            if nums[r] == 0:
                count_zeroes += 1

            # invalid window
            while count_zeroes > k:
                if nums[l] == 0:
                    count_zeroes -= 1

                l += 1

            # valid window
            curr_len = (r - l) + 1
            max_ones = max(max_ones, curr_len)

        return max_ones

        # Time Complexity: O(n)
        # Space Complexity: O(1)
