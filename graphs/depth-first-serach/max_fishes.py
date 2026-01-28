class Solution:
    def findMaxFish(self, grid):
        if not grid:
            return 0

        rows, cols = len(grid), len(grid[0])
        max_fishes = 0
        visited = set()

        def count_fish(i, j):
            if i < 0 or i >= rows or j < 0 or j >= cols or grid[i][j] <= 0 or (i,j) in visited:
                return 0

            visited.add((i, j))
            num_fishes = grid[i][j]

            neighbours = [(-1, 0), (1, 0), (0, -1), (0, 1)]
            for i_offset, j_offset in neighbours:
                r, c = i + i_offset, j + j_offset
                num_fishes += count_fish(r,c)

            return num_fishes

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] > 0:
                    max_fishes = max(max_fishes, count_fish(i, j))

        return max_fishes

        # Time Complexity: O(rows * cols)
        # Space Complexity: O(rows * cols)
