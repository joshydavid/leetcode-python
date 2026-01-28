from collections import deque

class Solution:
    def shortestPathBinaryMatrix(self, grid):
        if not grid or grid[0][0] == 1:
            return -1

        n = len(grid)
        q = deque([(0, 0, 1)]) # (row, col, length)
        visited = set()
        visited.add((0, 0))
        rows, cols = len(grid), len(grid[0])

        while q:
            i, j, length = q.popleft()
            if (i, j) == (n - 1, n - 1):
                return length

            directions = [
                (-1, 0), (1, 0), (0, -1), (0, 1),
                (1, 1), (-1, -1), (1, -1), (-1, 1)
            ]

            for i_offset, j_offset in directions:
                r, c = i + i_offset, j + j_offset
                if (0 <= r < rows) and (0 <= c < cols) and (r, c) not in visited and grid[r][c] == 0:
                    visited.add((r, c))
                    q.append((r, c, length + 1))

        return -1

        # Time Complexity: O(rows * cols)
        # Space Complexity: O(rows * cols)
