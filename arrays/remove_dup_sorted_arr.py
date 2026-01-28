class Solution:
    def removeDuplicates(self, nums):
        if not nums:
            return 0

        l = 0

        for r in range(len(nums)):
            if nums[r] == nums[l]:
                continue

            l += 1
            nums[l] = nums[r]

        return l + 1

        # Time Complexity: O(n)
        # Space Complexity: O(1)
