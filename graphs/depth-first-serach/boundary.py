class Solution:
    def surrounded_regions(self, grid):
        if not grid:
            return []

        rows, cols = len(grid), len(grid[0])
        X, O, SAFE = "X", "O", "S"

        def mark_safe(i, j):
            if i < 0 or i >= rows or j < 0 or j >= cols or grid[i][j] != O:
                return

            grid[i][j] = SAFE
            directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

            for i_offset, j_offset in directions:
                r, c = i + i_offset, j + j_offset
                mark_safe(r, c)

        for i in range(rows):
            for j in range(cols):
                if i == 0 or i == rows - 1 or j == 0 or j == cols - 1:
                    mark_safe(i, j)

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == SAFE:
                    grid[i][j] = O  # reverse back
                elif grid[i][j] == O:
                    grid[i][j] = X

        return grid


if __name__ == "__main__":
    solution = Solution()

    grid = [
        ["O", "X", "X", "X"],
        ["X", "O", "O", "X"],
        ["X", "O", "O", "X"],
        ["X", "X", "X", "X"],
    ]
    result = solution.surrounded_regions(grid)
    assert result == [
        ["O", "X", "X", "X"],
        ["X", "X", "X", "X"],
        ["X", "X", "X", "X"],
        ["X", "X", "X", "X"],
    ]
    print(result)
    print("Test Case 1 Passed!")
