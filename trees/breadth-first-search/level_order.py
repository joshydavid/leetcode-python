from collections import deque

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root):
        if not root:
            return []

        q = deque([root])
        result = []

        while q:
            level_order = []

            for _ in range(len(q)):
                node = q.popleft()
                level_order.append(node.val)

                if node.left:
                    q.append(node.left)

                if node.right:
                    q.append(node.right)

            result.append(level_order)

        return result

        # Time Complexity: O(n)
        # Space Complexity: O(n)
