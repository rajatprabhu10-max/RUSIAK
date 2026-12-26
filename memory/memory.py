import json
import os


class Memory:

    def __init__(self, filename="memory/data.json"):

        self.filename = filename

        os.makedirs(
            os.path.dirname(self.filename),
            exist_ok=True
        )

        if not os.path.exists(self.filename):
            self.save([])

        self.data = self.load()

    def load(self):

        try:
            with open(self.filename, "r") as file:
                return json.load(file)

        except (json.JSONDecodeError, OSError):
            return []

    def save(self, data):

        with open(self.filename, "w") as file:
            json.dump(data, file, indent=4)

    def add(self, question, response):

        entry = {
            "question": question,
            "response": response
        }

        self.data.append(entry)

        self.save(self.data)

    def get_all(self):

        return self.data

    def clear(self):

        self.data = []

        self.save(self.data)


if __name__ == "__main__":

    memory = Memory()

    memory.add(
        "What is AI?",
        "AI is artificial intelligence."
    )

    print(memory.get_all())
