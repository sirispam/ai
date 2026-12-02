n = int(input("Enter number of queens: "))

board = [['.' for _ in range(n)] for _ in range(n)]

def safe(row, col):
    for i in range(row):
        if board[i][col] == 'Q':
            return False

    for dr, dc in [(-1, -1), (-1, 1)]:
        r, c = row + dr, col + dc

        while 0 <= r < n and 0 <= c < n:
            if board[r][c] == 'Q':
                return False
            r += dr
            c += dc

    return True

def backtrack(row):
    if row == n:
        return True

    for col in range(n):
        if safe(row, col):
            board[row][col] = 'Q'

            if backtrack(row + 1):
                return True

            board[row][col] = '.'

    return False

if backtrack(0):
    print("\nSolution:")
    for row in board:
        print(' '.join(row))
else:
    print("No solution exists")