class Solution:
    def solve(self, board):
        """
        Do not return anything, modify board in-place instead.
        """
        if not board:
            return board

        rows, cols = len(board), len(board[0])

        def mark_safe(i, j):
            if i < 0 or i >= rows or j < 0 or j >= cols or board[i][j] != "O":
                return

            board[i][j] = "#"
            directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
            for i_offset, j_offset in directions:
                r, c = i + i_offset, j + j_offset
                mark_safe(r, c)

        for i in range(rows):
            for j in range(cols):
                if (i == 0 or i == rows - 1 or j == 0 or j == cols - 1) and board[i][j] == "O":
                    mark_safe(i, j)

        def mark_x(i, j):
            if i < 0 or i >= rows or j < 0 or j >= cols or board[i][j] != "O":
                return

            board[i][j] = "X"
            directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
            for i_offset, j_offset in directions:
                r, c = i + i_offset, j + j_offset
                mark_x(r, c)

        for i in range(rows):
            for j in range(cols):
                if board[i][j] == "O":
                    mark_x(i, j)
                elif board[i][j] == "#":
                    board[i][j] = "O"

       # Time Complexity: O(m * n) where m is the no. of rows, and n is the no. of columns
       # Space Complexity: O(m * n) allocate space in the call stack
