import heapq

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def mergeKLists(self, lists):
        min_heap = [(node.val, i, node) for i, node in enumerate(lists) if node]
        dummy = ListNode()
        curr = dummy

        while min_heap:
            val, i, node = heapq.heappop(min_heap)

            curr.next = node
            curr = node
            node = node.next

            if node:
                heapq.heappush(min_heap, (node.val, i, node))

        return dummy.next

        # Time Complexity: O(n log k)
        # Space Complexity: O(k)
