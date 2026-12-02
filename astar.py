start = [1, 2, 3, 4, 0, 6, 7, 5, 8]
goal = [1, 2, 3, 4, 5, 6, 7, 8, 0]

def h(s):
    d = 0

    for i in range(9):
        if s[i] != 0:
            j = s[i] - 1
            d += abs(i // 3 - j // 3) + abs(i % 3 - j % 3)

    return d

q = [(h(start), 0, [start])]
visited = set()

while q:
    q.sort()
    f, g, path = q.pop(0)
    s = path[-1]

    if tuple(s) in visited:
        continue

    visited.add(tuple(s))

    if s == goal:
        print("Moves:", g)

        for p in path:
            for i in range(0, 9, 3):
                print(p[i:i+3])
            print()

        break

    i = s.index(0)

    for j in range(9):
        if abs(i // 3 - j // 3) + abs(i % 3 - j % 3) == 1:
            n = s[:]
            n[i], n[j] = n[j], n[i]

            if tuple(n) not in visited:
                q.append((g + 1 + h(n), g + 1, path + [n]))