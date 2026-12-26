import numpy as np


class NeuralNetwork:

    def __init__(self, input_size, hidden_size, output_size):

        # Initialize random weights
        self.W1 = np.random.randn(input_size, hidden_size) * 0.5
        self.b1 = np.zeros((1, hidden_size))

        self.W2 = np.random.randn(hidden_size, output_size) * 0.5
        self.b2 = np.zeros((1, output_size))

    # Activation function
    def sigmoid(self, x):

        x = np.clip(x, -500, 500)

        return 1 / (1 + np.exp(-x))

    
    def calculate_loss(self, predictions, targets):

        epsilon = 1e-8

        predictions = np.clip(
            predictions,
            epsilon,
            1 - epsilon
        )

        loss = -np.mean(
            targets * np.log(predictions)
            + (1 - targets) * np.log(1 - predictions)
        )

        return loss

    # Forward propagation
    def forward(self, X):

        # Input layer to hidden layer
        self.Z1 = X @ self.W1 + self.b1
        self.A1 = self.sigmoid(self.Z1)

        # Hidden layer to output layer
        self.Z2 = self.A1 @ self.W2 + self.b2
        self.A2 = self.sigmoid(self.Z2)

        return self.A2
    # Backpropagation
    def backward(self, X, targets, learning_rate):

        m = X.shape[0]

        # Output layer error
        dZ2 = self.A2 - targets

        # Output layer gradients
        dW2 = (self.A1.T @ dZ2) / m
        db2 = np.sum(dZ2, axis=0, keepdims=True) / m

        # Hidden layer error
        dZ1 = (dZ2 @ self.W2.T) * self.A1 * (1 - self.A1)

        # Hidden layer gradients
        dW1 = (X.T @ dZ1) / m
        db1 = np.sum(dZ1, axis=0, keepdims=True) / m

        # Update weights and biases
        self.W2 -= learning_rate * dW2
        self.b2 -= learning_rate * db2

        self.W1 -= learning_rate * dW1
        self.b1 -= learning_rate * db1


if __name__ == "__main__":

    np.random.seed(42)

    # XOR training examples
    X = np.array([
        [0, 0],
        [0, 1],
        [1, 0],
        [1, 1]
    ])

    network = NeuralNetwork(
        input_size=2,
        hidden_size=3,
        output_size=1
    )

    predictions = network.forward(X)

    targets = np.array([
        [0],
        [1],
        [1],
        [0]
    ])

    loss = network.calculate_loss(predictions, targets)

    print("===== RUSIAK NEURAL NETWORK =====")
    print("Input shape:", X.shape)
    print("W1 shape:", network.W1.shape)
    print("W2 shape:", network.W2.shape)

    print("\nInitial predictions:")
    print(predictions)

    print("\nInitial loss:", loss)
