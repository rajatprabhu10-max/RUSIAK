
from reasoning.planner import Planner
from memory.memory import Memory


class Rusiak:

    def __init__(self):
        self.name = "RUSIAK"
        self.version = "0.2"

        self.planner = Planner()
        self.memory = Memory()

    def respond(self, question):

        question = question.strip()

        if not question:
            return "Please enter a question."

        plan = self.planner.create_plan(question)

        response = f"\n{self.name} V{self.version}\n"
        response += f"\nYour question: {question}\n"
        response += "\nMy reasoning plan:\n"

        for number, step in enumerate(plan, 1):
            response += f"{number}. {step}\n"

        # Save the interaction permanently
        self.memory.add(question, response)

        return response

    def show_memory(self):

        entries = self.memory.get_all()

        if not entries:
            return "Memory is empty."

        output = "\n===== RUSIAK MEMORY =====\n"

        for number, entry in enumerate(entries, 1):
            output += f"\n{number}. Question: {entry['question']}\n"
            output += f"   Response: {entry['response']}\n"

        return output


if __name__ == "__main__":

    ai = Rusiak()

    print("===== PROJECT RUSIAK =====")
    print("Type '/memory' to view memory.")
    print("Type 'exit' to stop.")

    while True:

        question = input("\nYou: ")

        if question.lower() == "exit":
            print("RUSIAK: Goodbye!")
            break

        elif question.lower() == "/memory":
            print(ai.show_memory())
            continue

        print(ai.respond(question))
