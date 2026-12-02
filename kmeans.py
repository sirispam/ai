points = [[1, 2], [1, 4], [2, 3],
          [8, 8], [9, 10], [10, 8]]

centers = [[1, 2], [8, 8]]
k = 2

for _ in range(10):
    clusters = [[] for i in range(k)]

    for x, y in points:
        d = [(x-a)**2 + (y-b)**2 for a, b in centers]
        clusters[d.index(min(d))].append([x, y])

    for i in range(k):
        c = clusters[i]

        if c:
            centers[i] = [
                sum(p[0] for p in c) / len(c),
                sum(p[1] for p in c) / len(c)
            ]

print("Centers:", centers)
print("Clusters:", clusters)