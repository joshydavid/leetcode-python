class Solution:
    def maxArea(self, height):
        max_area = 0
        l, r = 0, len(height) - 1

        while l < r:
            width = r - l
            curr_area = min(height[l], height[r]) * width
            max_area = max(max_area, curr_area)

            if height[l] < height[r]:
                l += 1
            else:
                r -= 1

        return max_area

        # Time Complexity: O(n)
        # Space Complexity: O(1)
