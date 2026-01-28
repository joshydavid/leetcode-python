from collections import deque

class Solution:
    def orangesRotting(self, grid):
        EMPTY, FRESH, ROTTEN = 0, 1, 2
        num_minutes = -1
        num_fresh = 0
        rows, cols = len(grid), len(grid[0])
        q = deque()

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == FRESH:
                    num_fresh += 1
                elif grid[i][j] == ROTTEN:
                    q.append((i,j))

        if num_fresh == EMPTY:
            return 0

        while q:
            num_minutes += 1

            for _ in range(len(q)):
                i, j = q.popleft()
                neighbours = [(-1, 0), (1, 0), (0, -1), (0, 1)]
                for i_offset, j_offset in neighbours:
                    r, c = i + i_offset, j + j_offset
                    if (0 <= r < rows) and (0 <= c < cols) and (grid[r][c] == FRESH):
                        grid[r][c] = ROTTEN
                        num_fresh -= 1
                        q.append((r, c))

        return num_minutes if num_fresh == 0 else -1

        # Time Complexity: O(rows * cols)
        # Space Complexity: O(rows * cols)
