class Solution:
    def number_of_islands(self, grid):
        if not grid:
            return 0

        WATER, LAND = 0, 1
        rows, cols = len(grid), len(grid[0])
        num_islands = 0

        def dfs(i, j):
            if i < 0 or i >= rows or j < 0 or j >= cols or grid[i][j] != LAND:
                return

            grid[i][j] = "#"
            directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

            for i_offset, j_offset in directions:
                r, c = i + i_offset, j + j_offset
                dfs(r, c)

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == LAND:
                    num_islands += 1
                    dfs(i, j)

        return num_islands
