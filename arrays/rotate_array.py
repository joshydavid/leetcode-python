class Solution:
    def rotate(self, nums):
        """
        Do not return anything, modify nums in-place instead.
        """

        k = k % len(nums)
        rotated = nums[-k:] + nums[:-k]

        for i in range(len(nums)):
            nums[i] = rotated[i]

        # Time Complexity: O(n)
        # Space Complexity: O(n)
