import heapq

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root, k):
        max_heap = []
        stack = [root]

        while stack:
            node = stack.pop()

            if node:
                if len(max_heap) < k:
                    heapq.heappush(max_heap, -node.val)
                elif -node.val > max_heap[0]:
                    heapq.heappushpop(max_heap, -node.val)

            stack.append(node.right) if node.right else None
            stack.append(node.left) if node.left else None


        return -max_heap[0]

        # Time Complexity: O(n log k)
        # Space Complexity: O(h + k)
