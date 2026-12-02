import pandas as pd

data = pd.read_csv("iris.csv")

n = len(data.columns) - 1
train, test = [], []

for i in range(len(data)):
    row = list(data.iloc[i])

    if i % 5 == 0:
        test.append(row)
    else:
        train.append(row)

correct = 0
k = 3

for x in test:
    dist = []

    for r in train:
        d = sum((x[j] - r[j])**2 for j in range(n))
        dist.append((d, r[-1]))

    dist.sort()

    labels = [r[1] for r in dist[:k]]
    pred = max(labels, key=labels.count)

    if pred == x[-1]:
        correct += 1

print("Accuracy:", correct / len(test))