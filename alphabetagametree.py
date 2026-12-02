tree = [
    [[3, 5], [6, 9]],
    [[1, 2], [0, -1]]
]

def ab(node, turn, a, b):
    if isinstance(node, int):
        return node

    best = -float('inf') if turn else float('inf')

    for child in node:
        v = ab(child, not turn, a, b)

        if turn:
            best = max(best, v)
            a = max(a, best)
        else:
            best = min(best, v)
            b = min(b, best)

        if a >= b:
            break

    return best

print("Best value:", ab(tree, True, -float('inf'), float('inf')))