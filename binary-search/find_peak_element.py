class Solution:
    def findPeakElement(self, nums):
        def is_feasible(mid):
            return nums[mid] > nums[mid + 1]

        l, r = 0, len(nums) - 1
        while l < r:
            mid = l + (r - l) // 2
            if is_feasible(mid):
                r = mid
            else:
                l = mid + 1

        return l

        # Time Complexity: O(log n)
        # Space Complexity: O(1)
