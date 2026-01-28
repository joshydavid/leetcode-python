from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parent.parent))

from binary_tree import create_binary_tree


class Solution:
    def inorderTraversal(self, root):
        if root is None:
            return []

        result = []

        def inorder(node):
            if node is None:
                return []

            inorder(node.left)
            result.append(node.val)
            inorder(node.right)

        inorder(root)
        return result


if __name__ == "__main__":
    solution = Solution()

    root = [1, None, 2, 3]
    bt = create_binary_tree(root)
    result = solution.inorderTraversal(bt)
    assert result == [1, 3, 2]
    print("Test Case 1 Passed!")
    print(result)
