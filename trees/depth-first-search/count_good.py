# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root) -> int:
        if not root:
            return 0

        stack = [(root, float("-inf"))]
        num_good = 0

        while stack:
            node, largest = stack.pop()

            if node.val >= largest:
                num_good += 1

            new_max = max(largest, node.val)

            stack.append((node.right, new_max)) if node.right else None
            stack.append((node.left, new_max)) if node.left else None

        return num_good

        # Time Complexity: O(n)
        # Space Complexity: O(h)
