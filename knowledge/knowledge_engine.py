import json
import os


class KnowledgeEngine:

    def __init__(self, filename="knowledge/knowledge_base.json"):

        self.filename = filename
        self.knowledge = self.load_knowledge()

    def load_knowledge(self):

        if not os.path.exists(self.filename):
            return {}

        try:
            with open(self.filename, "r") as file:
                return json.load(file)

        except (json.JSONDecodeError, OSError):
            return {}

    def search(self, question):

        question = question.lower().strip()

        for topic, information in self.knowledge.items():

            if topic in question:

                return {
                    "found": True,
                    "topic": topic,
                    "information": information["definition"]
                }

        return {
            "found": False,
            "information": "I don't have information about this topic yet."
        }


if __name__ == "__main__":

    engine = KnowledgeEngine()

    print("===== RUSIAK KNOWLEDGE ENGINE =====")
    print("Type 'exit' to stop.")

    while True:

        question = input("\nAsk RUSIAK: ")

        if question.lower() == "exit":
            break

        result = engine.search(question)

        if result["found"]:

            print("\nTopic:", result["topic"])
            print("Knowledge:", result["information"])

        else:

            print(result["information"])
