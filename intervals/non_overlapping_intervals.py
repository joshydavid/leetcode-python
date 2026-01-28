class Solution:
    def eraseOverlapIntervals(self, intervals):
        intervals.sort(key=lambda x:x[1])
        prev_end = intervals[0][1]
        num_removal = 0

        for curr_start, curr_end in intervals[1:]:
            if prev_end > curr_start:
                num_removal += 1
            else:
                prev_end = curr_end

        return num_removal

        # Time Complexity: O(n log n)
        # Space Complexity: O(1)
