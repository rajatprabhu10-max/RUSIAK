
from reasoning.planner import Planner


class Rusiak:

    def __init__(self):
        self.name = "RUSIAK"
        self.version = "0.1"
        self.memory = []
        self.planner = Planner()

    def respond(self, question):

        question = question.strip()

        if not question:
            return "Please enter a question."

        self.memory.append(question)

        plan = self.planner.create_plan(question)

        response = f"\n{self.name} V{self.version}\n"
        response += f"\nYour question: {question}\n"
        response += "\nMy reasoning plan:\n"

        for number, step in enumerate(plan, 1):
            response += f"{number}. {step}\n"

        return response

    def show_memory(self):

        if not self.memory:
            return "Memory is empty."

        return "\n".join(self.memory)


if __name__ == "__main__":

    ai = Rusiak()

    print("===== PROJECT RUSIAK =====")
    print("Type 'exit' to stop.")

    while True:

        question = input("\nYou: ")

        if question.lower() == "exit":
            print("RUSIAK: Goodbye!")
            break

        print(ai.respond(question))
