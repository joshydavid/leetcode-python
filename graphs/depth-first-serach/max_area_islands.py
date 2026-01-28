class Solution:
    def maxAreaOfIsland(self, grid):
        if not grid:
            return 0

        WATER, LAND = 0, 1
        rows, cols = len(grid), len(grid[0])
        max_area = 0

        def dfs(i, j):
            if i < 0 or i >= rows or j < 0 or j >= cols or grid[i][j] != LAND:
                return 0

            grid[i][j] = WATER
            curr_area = 1

            neighbours = [(-1, 0), (1, 0), (0, -1), (0, 1)]
            for i_offset, j_offset in neighbours:
                r, c = i + i_offset, j + j_offset
                curr_area += dfs(r, c)

            return curr_area

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == LAND:
                    max_area = max(max_area, dfs(i, j))

        return max_area

        # Time Complexity: O(rows * cols)
        # Space Complexity: O(rows * cols)
