from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parent.parent))

from binary_tree import create_binary_tree


class Solution:
    def findMaxVal(self, root):
        if root is None:
            return 0

        if not root.left and not root.right:
            return root.val

        left = self.findMaxVal(root.left)
        right = self.findMaxVal(root.right)

        return max(left, right, root.val)


if __name__ == "__main__":

    root = [4, 2, 7, 1, 3, 6, 9]
    bt = create_binary_tree(root)

    solution = Solution()

    result = solution.findMaxVal(bt)
    assert result == 9
    print(result)
    print("Test Case 1 Passed!")
