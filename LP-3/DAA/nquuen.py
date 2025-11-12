def is_safe(board, row, col):
    N = len(board)

    # Check column on upper side
    for i in range(row):
        if board[i][col] == 1:
            return False

    # Check upper diagonal on left side
    i, j = row - 1, col - 1
    while i >= 0 and j >= 0:
        if board[i][j] == 1:
            return False
        i -= 1
        j -= 1

    # Check upper diagonal on right side
    i, j = row - 1, col + 1
    while i >= 0 and j < N:
        if board[i][j] == 1:
            return False
        i -= 1
        j += 1

    return True


def solve_n_queens(board, row):
    N = len(board)
    if row == N:
        print_board(board)
        print()
        return  # To print all solutions (not stop at first)

    for col in range(N):
        if is_safe(board, row, col):
            board[row][col] = 1
            solve_n_queens(board, row + 1)
            board[row][col] = 0  # Backtrack


def print_board(board):
    for row in board:
        print(" ".join('Q' if x == 1 else '.' for x in row))


if __name__ == "__main__":
    N = int(input("Enter the size of the board: "))
    board = [[0 for _ in range(N)] for _ in range(N)]
    solve_n_queens(board, 0)
