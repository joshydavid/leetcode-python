from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parent.parent))

from binary_tree import TreeNode


class Solution:
    def preorder(self, root):
        """
        - visit parent
        - visit left child
        - visit right child
        """

        if root is None:
            return

        print(root.val, end=" ")
        self.preorder(root.left)
        self.preorder(root.right)

    def inorder(self, root):
        """
        - visit left child
        - visit parent
        - visit right child
        """

        if root is None:
            return

        self.inorder(root.left)
        print(root.val, end=" ")
        self.inorder(root.right)

    def postorder(self, root):
        """
        - visit left child
        - visit right child
        - visit parent
        """

        if root is None:
            return

        self.postorder(root.left)
        self.postorder(root.right)
        print(root.val, end=" ")

    def print_traversal(self, traversal_func, root, traversal_name):
        """
        Generic function to print tree traversal.
        """

        print(f"{traversal_name} Traversal:")
        traversal_func(root)
        print("\n")


if __name__ == "__main__":
    root = TreeNode(1)
    root.left = TreeNode(2)
    root.right = TreeNode(3)
    root.left.left = TreeNode(4)
    root.left.right = TreeNode(5)

    solution = Solution()

    solution.print_traversal(solution.preorder, root, "Pre-order")  # Output: 1 2 4 5 3
    solution.print_traversal(
        solution.postorder, root, "Post-order"
    )  # Output: 4 5 2 3 1
    solution.print_traversal(solution.inorder, root, "In-order")  # Output: 4 2 5 1 3
