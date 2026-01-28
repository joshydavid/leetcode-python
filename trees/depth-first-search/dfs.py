class Solution:
    def dfs(self, root):
        # base case
        if root is None:
            return some value

        ...

        left = self.dfs(root.left)
        right = self.dfs(root.right)
        return value based on left and right
