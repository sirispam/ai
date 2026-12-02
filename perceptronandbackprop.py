import numpy as np
 
X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
y = np.array([0, 1, 1, 1])
 
weights = np.zeros(2)
bias = 0
lr = 0.1
 
for _ in range(10):
    for i in range(len(X)):
        prediction = 1 if np.dot(X[i], weights) + bias >= 0 else 0
        error = y[i] - prediction
        weights += lr * error * X[i]
        bias += lr * error
 
print("Perceptron Output:")
for row in X:
    print(1 if np.dot(row, weights) + bias >= 0 else 0)
 
X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
y = np.array([[0], [1], [1], [0]])
 
np.random.seed(1)
w1 = np.random.rand(2, 2)
w2 = np.random.rand(2, 1)
lr = 0.5
 
for _ in range(10000):
    hidden = 1 / (1 + np.exp(-(X @ w1)))
    output = 1 / (1 + np.exp(-(hidden @ w2)))
 
    error = y - output
    delta2 = error * output * (1 - output)
    delta1 = (delta2 @ w2.T) * hidden * (1 - hidden)
 
    w2 += lr * hidden.T @ delta2
    w1 += lr * X.T @ delta1
 
print("Backpropagation Output:")
print(np.round(output, 2))
print("Error:", round(np.mean((y - output) ** 2), 4))
