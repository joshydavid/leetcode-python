# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSymmetric(self, root):
        def is_sym(p, q):
            if not p and not q:
                return True

            if (not p and q) or (p and not q):
                return False

            if p.val != q.val:
                return False

            return is_sym(p.left, q.right) and is_sym(p.right, q.left)

        return is_sym(root, root)

    def isSymmetric(self, root):
            if not root:
                return True

            stack = [(root, root)]

            while stack:
                node1, node2 = stack.pop()

                if not node1 and not node2:
                    continue

                if (node1 and not node2) or (not node1 and node2):
                    return False

                if node1.val != node2.val:
                    return False

                stack.append((node1.left, node2.right))
                stack.append((node1.right, node2.left))

            return True

            # Time Complexity: O(n)
            # Space Complexity: O(h)
