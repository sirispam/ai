board = ['X', 'O', 'X', 'O', 'X', ' ', ' ', ' ', 'O']

wins = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6)
]

def minimax(turn):
    for a, b, c in wins:
        if board[a] == board[b] == board[c] != ' ':
            return 1 if board[a] == 'X' else -1

    if ' ' not in board:
        return 0

    scores = []

    for i in range(9):
        if board[i] == ' ':
            board[i] = turn
            scores.append(minimax('O' if turn == 'X' else 'X'))
            board[i] = ' '

    return max(scores) if turn == 'X' else min(scores)


best = -2
move = -1

for i in range(9):
    if board[i] == ' ':
        board[i] = 'X'
        score = minimax('O')
        board[i] = ' '

        if score > best:
            best, move = score, i

if move != -1:
    board[move] = 'X'

for i in range(0, 9, 3):
    print(' | '.join(board[i:i+3]))