class Solution:
    def rotate(self, nums, k):
        k = k % len(nums)

        l, r = 0, len(nums) - 1
        self._reverse_arr(l, r, nums)

        l, r = 0, k - 1
        self._reverse_arr(l, r, nums)

        l, r = k, len(nums) - 1
        self._reverse_arr(l, r, nums)

        return nums

    def _reverse_arr(self, l, r, nums):
        while l <= r:
            nums[l], nums[r] = nums[r], nums[l]
            l += 1
            r -= 1

        return nums

    # Time Complexity: O(n)
    # Space Complexity: O(1)
