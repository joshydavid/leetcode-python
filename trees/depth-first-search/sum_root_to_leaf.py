from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parent.parent))

from binary_tree import create_binary_tree


class Solution:
    def sumNumbers(self, root):
        if root is None:
            return 0

        def dfs(node, curr_sum):
            if node is None:
                return 0

            curr_sum = (curr_sum * 10) + node.val

            if not node.left and not node.right:
                return curr_sum

            left = dfs(node.left, curr_sum)
            right = dfs(node.right, curr_sum)

            return left + right

        return dfs(root, 0)


if __name__ == "__main__":

    root = [1, 2, 3]
    bt = create_binary_tree(root)

    solution = Solution()

    result = solution.sumNumbers(bt)
    assert result == 25
    print(result)
    print("Test Case 1 Passed!")
