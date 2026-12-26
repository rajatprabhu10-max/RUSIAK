class Neuron:

    def __init__(self, weight=0.0, bias=0.0):
        self.weight = weight
        self.bias = bias

    def forward(self, input_value):

        output = (
            self.weight * input_value
            + self.bias
        )

        return output


if __name__ == "__main__":

    neuron = Neuron(
        weight=2.0,
        bias=0.0
    )

    print("===== RUSIAK ARTIFICIAL NEURON =====")

    inputs = [1, 2, 3, 4, 5]

    for value in inputs:

        prediction = neuron.forward(value)

        print("Input:", value, "| Output:", prediction)
