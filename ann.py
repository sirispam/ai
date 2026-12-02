import math
import random

random.seed(1)

X = [[0, 0], [0, 1], [1, 0], [1, 1]]
Y = [0, 1, 1, 0]

def sig(x):
    return 1 / (1 + math.exp(-x))

w = [[random.random(), random.random()] for _ in range(4)]
v = [random.random() for _ in range(4)]
b = [0] * 4
c = 0
lr = 0.5

def forward(x):
    h = [
        sig(x[0] * w[j][0] + x[1] * w[j][1] + b[j])
        for j in range(4)
    ]
    o = sig(sum(h[j] * v[j] for j in range(4)) + c)
    return h, o

for _ in range(10000):
    for x, y in zip(X, Y):
        h, o = forward(x)
        d = (y - o) * o * (1 - o)

        for j in range(4):
            dh = d * v[j] * h[j] * (1 - h[j])
            v[j] += lr * d * h[j]

            for k in range(2):
                w[j][k] += lr * dh * x[k]

            b[j] += lr * dh

        c += lr * d

for x in X:
    print(x, "->", round(forward(x)[1]))