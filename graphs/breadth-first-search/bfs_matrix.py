from collections import deque


class Solution:
    def bfs(self, grid):
        rows, cols = len(grid), len(grid[0])
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # up, down, left, right

        visited = set()
        queue = [(0, 0)]  # start at top left
        visited.add((0, 0))

        while queue:
            i, j = queue.popleft()

            # process neighbours
            for i_offset, j_offset in directions:
                r, c = i + i_offset, j + j_offset

                # check bound and if neighbour is visited
                if (0 <= r < rows) and (0 <= c < cols) and (r, c) not in visited:
                    queue.append((r, c))
                    visited.add((r, c))
