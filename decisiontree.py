import pandas as pd
import math

data = pd.read_csv("tennis.csv")

cols = list(data.columns)

rows = [list(data.iloc[i]) for i in range(len(data))]

def entropy(rows):
    y = [r[-1] for r in rows]
    e = 0

    for v in set(y):
        p = y.count(v) / len(y)
        e -= p * math.log2(p)

    return e

def gain(rows, a):
    g = entropy(rows)

    for v in set(r[a] for r in rows):
        sub = [r for r in rows if r[a] == v]
        g -= len(sub) / len(rows) * entropy(sub)

    return g

def build(rows, attrs):
    y = [r[-1] for r in rows]

    if len(set(y)) == 1:
        return y[0]

    if not attrs:
        return max(y, key=y.count)

    a = max(attrs, key=lambda i: gain(rows, i))

    tree = {cols[a]: {}}

    for v in set(r[a] for r in rows):
        sub = [r for r in rows if r[a] == v]

        tree[cols[a]][v] = build(
            sub, [i for i in attrs if i != a]
        )

    return tree

print(build(rows, list(range(len(cols) - 1))))