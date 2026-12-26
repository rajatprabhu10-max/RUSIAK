
from learning.model import Model


class TrainableNeuron:

    def __init__(self, weight=0.5, bias=0.0, learning_rate=0.01):

        self.weight = weight
        self.bias = bias
        self.learning_rate = learning_rate

    def predict(self, x):

        return self.weight * x + self.bias

    def train(self, inputs, targets):

        total_weight_gradient = 0
        total_bias_gradient = 0
        total_loss = 0

        count = len(inputs)

        for x, expected in zip(inputs, targets):

            prediction = self.predict(x)
            error = prediction - expected

            total_weight_gradient += error * x
            total_bias_gradient += error

            total_loss += 0.5 * error ** 2

        weight_gradient = total_weight_gradient / count
        bias_gradient = total_bias_gradient / count

        average_loss = total_loss / count

        self.weight -= self.learning_rate * weight_gradient
        self.bias -= self.learning_rate * bias_gradient

        return average_loss


if __name__ == "__main__":

    neuron = TrainableNeuron()

    inputs = [1, 2, 3, 4, 5]
    targets = [2, 4, 6, 8, 10]

    print("===== RUSIAK TRAINING =====")

    for epoch in range(2000):

        loss = neuron.train(inputs, targets)

        if (epoch + 1) % 200 == 0:

            print(
                "Epoch:", epoch + 1,
                "| Loss:", round(loss, 6)
            )

    print("\n===== TRAINING COMPLETED =====")

    print("Weight:", neuron.weight)
    print("Bias:", neuron.bias)

    # Save trained model
    model = Model()
    model.save(neuron.weight, neuron.bias)
