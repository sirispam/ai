from tensorflow.keras import Sequential
from tensorflow.keras.layers import *
from tensorflow.keras.datasets import mnist

(x, y), (xt, yt) = mnist.load_data()

x = x.reshape(-1, 28, 28, 1) / 255.0
xt = xt.reshape(-1, 28, 28, 1) / 255.0

model = Sequential([
    Input(shape=(28, 28, 1)),
    Conv2D(32, 3, activation='relu'),
    MaxPooling2D(2),
    Flatten(),
    Dense(10, activation='softmax')
])

model.compile(
    optimizer='adam',
    loss='sparse_categorical_crossentropy',
    metrics=['accuracy']
)

model.fit(x, y, epochs=3)

print("Accuracy:", model.evaluate(xt, yt)[1])