import math

data = [1, 1.2, 0.8, 1.1, 0.9, 5, 5.2, 4.8, 5.1, 4.9]
m = [0, 6]
s = [1, 1]
p = [0.5, 0.5]

def pdf(x, m, s):
    return math.exp(-(x - m)**2 / (2 * s * s)) / s

for _ in range(50):
    r = [[], []]

    for x in data:
        a = p[0] * pdf(x, m[0], s[0])
        b = p[1] * pdf(x, m[1], s[1])

        r[0].append(a / (a + b))
        r[1].append(b / (a + b))

    for j in range(2):
        n = sum(r[j])
        m[j] = sum(w * x for w, x in zip(r[j], data)) / n
        s[j] = math.sqrt(
            sum(w * (x - m[j])**2 for w, x in zip(r[j], data)) / n
        )
        p[j] = n / len(data)

print("Means:", m)
print("Standard deviations:", s)
print("Weights:", p)