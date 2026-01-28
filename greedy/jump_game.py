class Solution:
    def canJump(self, nums):
        goal = len(nums) - 1

        for i in range(goal, -1, -1):
            max_jump = nums[i]
            if i + max_jump >= goal:
                goal = i

        return goal == 0

        # Time Complexity: O(n)
        # Space Complexity: O(1)
