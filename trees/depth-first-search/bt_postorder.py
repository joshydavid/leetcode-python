from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parent.parent))

from binary_tree import create_binary_tree


class Solution:
    def postorderTraversal(self, root):
        if root is None:
            return []

        result = []

        def postorder(node):
            if node is None:
                return []

            postorder(node.left)
            postorder(node.right)
            result.append(node.val)

        postorder(root)
        return result


if __name__ == "__main__":
    solution = Solution()

    root = [1, None, 2, 3]
    bt = create_binary_tree(root)
    result = solution.postorderTraversal(bt)
    assert result == [3, 2, 1]
    print("Test Case 1 Passed!")
    print(result)
