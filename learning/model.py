
import json
import os


class Model:

    def __init__(self, filename="learning/model.json"):

        self.filename = filename

    def save(self, weight, bias):

        data = {
            "weight": weight,
            "bias": bias
        }

        with open(self.filename, "w") as file:
            json.dump(data, file, indent=4)

        print("RUSIAK model saved successfully!")

    def load(self):

        if not os.path.exists(self.filename):
            print("No trained model found.")
            return None

        with open(self.filename, "r") as file:
            data = json.load(file)

        print("RUSIAK model loaded successfully!")

        return data
