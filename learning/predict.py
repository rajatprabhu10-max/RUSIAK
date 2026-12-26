
from learning.model import Model
from learning.train import TrainableNeuron


print("===== RUSIAK MODEL LOADER =====")

# Load saved parameters
model = Model()
saved_data = model.load()

if saved_data is not None:

    # Reconstruct the trained neuron
    neuron = TrainableNeuron(
        weight=saved_data["weight"],
        bias=saved_data["bias"]
    )

    print("\n===== SAVED MODEL PREDICTIONS =====")

    inputs = [1, 2, 3, 4, 5, 10, 20]

    for x in inputs:

        prediction = neuron.predict(x)

        print(
            "Input:", x,
            "| Prediction:", round(prediction, 4)
        )
