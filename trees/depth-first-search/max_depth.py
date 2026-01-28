from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parent.parent))

from binary_tree import create_binary_tree


class Solution:
    def maxDepth(self, root):
        if root is None:
            return 0

        left = self.maxDepth(root.left)
        right = self.maxDepth(root.right)

        return max(left, right) + 1


if __name__ == "__main__":

    root = [4, 2, 7, 1, None, 6, 9, None, 8, None, None, None, None, None, None]
    bt = create_binary_tree(root)

    solution = Solution()

    result = solution.maxDepth(bt)
    assert result == 4
    print(result)
    print("Test Case 1 Passed!")
