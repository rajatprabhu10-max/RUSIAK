
import re

from reasoning.classifier import Classifier
from reasoning.planner import Planner
from reasoning.math_solver import MathSolver


class ReasoningEngine:

    def __init__(self):

        self.classifier = Classifier()
        self.planner = Planner()
        self.math_solver = MathSolver()

    def is_numeric_expression(self, question):

        pattern = r"[0-9\s.+\-*/%^()×÷]+"

        if not re.fullmatch(pattern, question):
            return False

        operators = "+-*/%^×÷"

        return any(symbol in question for symbol in operators)

    def process(self, question):

        question = question.strip()

        if not question:
            return "Please enter a question."

        # Step 1: Classify the question
        category = self.classifier.classify(question)

        # Step 2: Generate a reasoning plan
        plan = self.planner.create_plan(question)

        result = []

        result.append("===== RUSIAK REASONING ENGINE =====")
        result.append(f"Input: {question}")
        result.append(f"Category: {category}")

        # Step 3: Display reasoning plan
        result.append("\nExecution Process:")

        for number, step in enumerate(plan, 1):
            result.append(f"Step {number}: {step}")

        # Step 4: Check whether input is a numerical expression
        if self.is_numeric_expression(question):

            calculation = self.math_solver.calculate(question)

            if calculation["success"]:

                result.append("\n===== SOLUTION =====")
                result.append(f"Answer: {calculation['result']}")
                result.append("\nProcessing status: Calculation completed.")

            else:

                result.append("\nCalculation error: " + calculation["error"])

        else:

            result.append("\nProcessing status: Plan executed.")
            result.append(
                "Problem-solving support for this category is not implemented yet."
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
