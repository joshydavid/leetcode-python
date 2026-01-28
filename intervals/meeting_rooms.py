"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals):
        if not intervals:
            return True

        intervals.sort(key=lambda x:x.start)

        for i in range(1, len(intervals)):
            curr, prev = intervals[i], intervals[i - 1]
            if curr.start < prev.end:
                return False

        return True

    # Time Complexity: O(n logn)
    # Space Complexity: O(1)
