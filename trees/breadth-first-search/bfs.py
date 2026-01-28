from collections import deque


class Solution:
    def bfs(self, root):
        if root is None:
            return []

        result = []
        queue = deque([root])

        while queue:
            level = []
            for _ in range(len(queue)):
                curr_node = queue.popleft()
                level.append(curr_node.val)

                if curr_node.left:
                    queue.append(curr_node.left)

                if curr_node.right:
                    queue.append(curr_node.right)

            result.append(level)

        return result
