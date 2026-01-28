import heapq

"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals):
        intervals.sort(key=lambda x:x.start)
        min_heap = [] # ending times

        for interval in intervals:
            # if the prev meeting ends before the next one starts, we can reuse the existing room
            if min_heap and min_heap[0] <= interval.start:
                heapq.heappop(min_heap) # a room got freed

            heapq.heappush(min_heap, interval.end)

        return len(min_heap)

        # Time Complexity: O(n log n)
        # Space Complexity: O(n)
