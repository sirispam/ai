def minimax(depth, node, maximizing, values, max_depth):
    if depth == max_depth:
        return values[node]

    if maximizing:
        return max(
            minimax(depth + 1, node * 2, False, values, max_depth),
            minimax(depth + 1, node * 2 + 1, False, values, max_depth)
        )
    else:
        return min(
            minimax(depth + 1, node * 2, True, values, max_depth),
            minimax(depth + 1, node * 2 + 1, True, values, max_depth)
        )

values = list(map(int, input("Enter 8 leaf values: ").split()))

print("Best value:", minimax(0, 0, True, values, 3))