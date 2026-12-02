import pandas as pd

data = pd.read_csv("enjoysport.csv")

n = len(data.columns) - 1
h = ['0'] * n

for i in range(len(data)):
    if data.iloc[i, n] == 'Yes':
        for j in range(n):
            v = data.iloc[i, j]

            if h[j] == '0':
                h[j] = v
            elif h[j] != v:
                h[j] = '?'

print("Hypothesis:", h)
