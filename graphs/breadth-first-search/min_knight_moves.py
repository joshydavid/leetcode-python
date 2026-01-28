from collections import deque


class Solution:
    def minimum_knight_moves(self, x, y):
        # right 2, top 1
        # right 2, down 1
        # left 2, top 1
        # left 2, down 1
        # right 1, top 2
        # right 1, down 2
        # left 1, top 2
        # left 1, down 2

        directions = [
            (2, 1),
            (2, -1),
            (-2, 1),
            (-2, -1),
            (1, 2),
            (1, -2),
            (-1, 2),
            (-1, -2),
        ]

        visited = {(0, 0)}
        queue = deque([(0, 0, 0)])  # (x, y, no_moves)

        while queue:
            curr_x, curr_y, no_moves = queue.popleft()
            if (curr_x, curr_y) == (x, y):
                return no_moves

            # process neighbours
            for i_offset, j_offset in directions:
                r, c = curr_x + i_offset, curr_y + j_offset
                if (r, c) in visited:
                    continue

                queue.append((r, c, no_moves + 1))
                visited.add((r, c))

        return -1


if __name__ == "__main__":
    solution = Solution()

    x = 1
    y = 2
    result = solution.minimum_knight_moves(x, y)
    assert result == 1
    print(result)
    print("Test Case 1 Passed!")
