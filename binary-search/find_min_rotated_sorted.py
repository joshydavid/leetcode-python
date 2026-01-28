class Solution:
    def findMin(self, nums):
        def is_feasible(index):
            return nums[index] < nums[-1]

        l, r = 0, len(nums) - 1
        while l < r:
            mid = l + (r - l) // 2
            if is_feasible(mid):
                r = mid
            else:
                l = mid + 1

        return nums[l]

        # Time Complexity: O(log n)
        # Space Complexity: O(1)
