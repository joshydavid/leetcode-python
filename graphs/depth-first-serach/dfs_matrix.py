class Solution:
    def dfs_matrix(self, grid):
        if not grid:
            return []

        rows, cols = len(grid), len(grid[0])
        visited = (
            set()
        )  # if need to maintain the integrity, use a set else just modify in-place

        def dfs(i, j):
            if i < 0 or i >= rows or j < 0 or j >= cols or (i, j) in visited:
                return

            visited.add((i, j))
            directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # up, down, left, right
            for i_offset, j_offset in directions:
                r, c = i + i_offset, j + j_offset
                dfs(r, c)

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1:  # fulfill certain conditions
                    # process something
                    dfs(i, j)

        # return as per question
