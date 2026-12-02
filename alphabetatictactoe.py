board = ['X', 'O', 'X', 'O', 'X', ' ', ' ', ' ', 'O']

wins = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6)
]

def ab(turn, a, b):
    for i, j, k in wins:
        if board[i] == board[j] == board[k] != ' ':
            return 1 if board[i] == 'X' else -1

    if ' ' not in board:
        return 0

    best = -2 if turn == 'X' else 2

    for i in range(9):
        if board[i] == ' ':
            board[i] = turn
            v = ab('O' if turn == 'X' else 'X', a, b)
            board[i] = ' '

            if turn == 'X':
                best = max(best, v)
                a = max(a, best)
            else:
                best = min(best, v)
                b = min(b, best)

            if a >= b:
                break

    return best


best = -2
move = -1

for i in range(9):
    if board[i] == ' ':
        board[i] = 'X'
        v = ab('O', -2, 2)
        board[i] = ' '

        if v > best:
            best, move = v, i

if move != -1:
    board[move] = 'X'

for i in range(0, 9, 3):
    print(' | '.join(board[i:i+3]))