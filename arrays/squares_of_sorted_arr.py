class Solution:
    def sortedSquares(self, nums):
        """
        [-4,-1,0,3,10]

        [4, 1, 0, 3, 10]
            L  R
        [100, 16, 9, 1, 0]
        [0, 1, 9, 16, 100]
        """

        if not nums:
            return []

        l, r = 0, len(nums) - 1
        result = []

        while l <= r:
            if abs(nums[l]) > abs(nums[r]):
                result.append(nums[l] ** 2)
                l += 1
            else:
                result.append(nums[r] ** 2)
                r -= 1

        return result[::-1]

        # Time Complexity: O(n)
        # Space Complexity: O(n)
