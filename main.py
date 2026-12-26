class Rusiak:
    def __init__(self):
        self.name = "RUSIAK"
        self.version = "0.1"
        self.memory = []

    def understand(self, question):
        return question.strip()

    def reason(self, question):
        steps = [
            "Understand the problem",
            "Identify important information",
            "Develop a possible solution",
            "Verify the solution"
        ]
        return steps

    def respond(self, question):
        question = self.understand(question)

        if not question:
            return "Please enter a question."

        steps = self.reason(question)

        self.memory.append(question)

        response = f"""
Hello! I am {self.name} V{self.version}.

Your question:
{question}

My reasoning plan:
"""

        for i, step in enumerate(steps, 1):
            response += f"{i}. {step}\n"

        response += "\nI am still learning. My reasoning engine will improve in future versions."

        return response


if __name__ == "__main__":
    ai = Rusiak()

    print("=== PROJECT RUSIAK ===")

    while True:
        question = input("\nYou: ")

        if question.lower() == "exit":
            print("RUSIAK: Goodbye!")
            break

        print("\nRUSIAK:", ai.respond(question))
