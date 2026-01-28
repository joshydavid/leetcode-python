class Solution:
    def closedIsland(self, grid):
        """
        - dfs to flood with water
        - dfs again to count closed
        """

        if not grid:
            return 0

        LAND, WATER = 0, 1
        rows, cols = len(grid), len(grid[0])
        num_closed = 0

        def dfs(i, j):
            if i < 0 or i >= rows or j < 0 or j >= cols or grid[i][j] != LAND:
                return

            grid[i][j] = WATER
            neighbours = [(-1, 0), (1, 0), (0, -1), (0, 1)]

            for i_offset, j_offset in neighbours:
                r, c = i + i_offset, j + j_offset
                dfs(r, c)

        for i in range(rows):
            for j in range(cols):
                if (i == 0 or i == rows - 1 or j == 0 or j == cols - 1) and grid[i][j] == LAND:
                    dfs(i, j)

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == LAND:
                    num_closed += 1
                    dfs(i, j)

        return num_closed

        # Time Complexity: O(rows * cols)
        # Space Complexity: O(rows * cols)
