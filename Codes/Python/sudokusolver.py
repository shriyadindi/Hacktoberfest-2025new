class Solution:
    def solveSudoku(self, board):
        def is_valid(r, c, num):
            # Check row
            for i in range(9):
                if board[r][i] == num:
                    return False
            # Check column
            for i in range(9):
                if board[i][c] == num:
                    return False
            # Check 3x3 subgrid
            box_r, box_c = 3 * (r // 3), 3 * (c // 3)
            for i in range(box_r, box_r + 3):
                for j in range(box_c, box_c + 3):
                    if board[i][j] == num:
                        return False
            return True

        def backtrack():
            for r in range(9):
                for c in range(9):
                    if board[r][c] == ".":
                        for num in "123456789":
                            if is_valid(r, c, num):
                                board[r][c] = num
                                if backtrack():
                                    return True
                                board[r][c] = "."
                        return False
            return True

        backtrack()
        return board


# Example Test
sudoku_board = [
["5","3",".",".","7",".",".",".","."],
["6",".",".","1","9","5",".",".","."],
[".","9","8",".",".",".",".","6","."],
["8",".",".",".","6",".",".",".","3"],
["4",".",".","8",".","3",".",".","1"],
["7",".",".",".","2",".",".",".","6"],
[".","6",".",".",".",".","2","8","."],
[".",".",".","4","1","9",".",".","5"],
[".",".",".",".","8",".",".","7","9"]
]

solver = Solution()
solver.solveSudoku(sudoku_board)

for row in sudoku_board:
    print(row)
