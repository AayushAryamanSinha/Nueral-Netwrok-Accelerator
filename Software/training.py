import numpy as np
from Software.neuralnetwork import NeuralNetwork
from Software.dataset import X_train, y_train, X_test, y_test


model = NeuralNetwork(784, 128, 64, 10)

epochs = 10
batch_size = 64
learning_rate = 0.1

rng = np.random.default_rng(42)

for epoch in range(epochs):

    indices = rng.permutation(len(X_train))

    total_loss = 0
    correct = 0

    for i in range(0, len(X_train), batch_size):

        batch_indices = indices[i:i + batch_size]

        X = X_train[batch_indices].T
        y = y_train[batch_indices]

        # Forward propagation
        output = model.forward(X)

        # Calculate loss
        loss = model.cross_entropy(output, y)

        # Backpropagation
        model.backward(X, y)

        # Gradient descent
        model.update_weights(learning_rate)

        # Track performance
        total_loss += loss * len(y)

        predictions = np.argmax(output, axis=0)
        correct += np.sum(predictions == y)

    avg_loss = total_loss / len(X_train)
    accuracy = correct / len(X_train)

    print(
        f"Epoch {epoch + 1}/{epochs} | "
        f"Loss: {avg_loss:.4f} | "
        f"Training Accuracy: {accuracy * 100:.2f}%"
    )


# Evaluate on unseen images
test_output = model.forward(X_test.T)

test_predictions = np.argmax(test_output, axis=0)

test_accuracy = np.mean(test_predictions == y_test)

print(f"Test Accuracy: {test_accuracy * 100:.2f}%")


# Save trained parameters
np.savez(
    "weights.npz",
    W1=model.W1,
    b1=model.b1,
    W2=model.W2,
    b2=model.b2,
    W3=model.W3,
    b3=model.b3
)