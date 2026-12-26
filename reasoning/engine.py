
from reasoning.classifier import Classifier
from reasoning.planner import Planner


class ReasoningEngine:

    def __init__(self):

        self.classifier = Classifier()
        self.planner = Planner()

    def process(self, question):

        question = question.strip()

        if not question:
            return "Please enter a question."

        # Step 1: Classify the question
        category = self.classifier.classify(question)

        # Step 2: Generate a reasoning plan
        plan = self.planner.create_plan(question)

        # Step 3: Prepare reasoning output
        result = []

        result.append("===== RUSIAK REASONING ENGINE =====")
        result.append(f"Input: {question}")
        result.append(f"Category: {category}")
        result.append("\nExecution Process:")

        # Step 4: Process each planned step
        for number, step in enumerate(plan, 1):

            result.append(
                f"Step {number}: {step}"
            )

        # Step 5: Return intermediate result
        result.append("\nProcessing status: Plan executed.")
        result.append(
            "Note: Actual problem solving is not implemented yet."
        )

        return "\n".join(result)


if __name__ == "__main__":

    engine = ReasoningEngine()

    print("===== PROJECT RUSIAK =====")
    print("Type 'exit' to stop.")

    while True:

        question = input("\nYou: ")

        if question.lower() == "exit":
            break

        print(engine.process(question))
