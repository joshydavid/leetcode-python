class Solution:
    def merge(self, intervals):
        intervals.sort(key=lambda intervals:intervals[0])
        stack = []

        for interval in intervals:
            if stack and interval[0] <= stack[-1][1]:
                prev_start, prev_end = stack[-1]
                stack[-1] = [prev_start, max(prev_end, interval[1])]
            else:
                stack.append(interval)

        return stack

        # Time Complexity: O(n)
        # Space Complexity: O(n)
