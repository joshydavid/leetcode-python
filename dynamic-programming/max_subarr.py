class Solution:
    def maxSubArray(self, nums):
        if not nums:
            return 0

        n = len(nums)
        dp = [0] * n
        dp[0] = nums[0]
        largest = dp[0]

        for i in range(1, n):
            dp[i] = max(nums[i], dp[i - 1] + nums[i])
            largest = max(largest, dp[i])

        return largest

        # Time Complexity: O(n)
        # Space Complexity: O(n)
