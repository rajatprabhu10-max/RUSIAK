
from reasoning.classifier import Classifier


class Planner:

    def __init__(self):
        self.classifier = Classifier()

    def create_plan(self, problem):

        problem = problem.strip()

        if not problem:
            return ["No problem provided."]

        category = self.classifier.classify(problem)

        # Mathematical reasoning workflow
        if category in [
            "mathematics", "arithmetic", "powers",
            "roots", "fractions", "algebra",
            "equations", "calculus", "trigonometry",
            "statistics", "linear_algebra"
        ]:

            return [
                "Identify the mathematical problem",
                "Extract the given information",
                "Identify the relevant mathematical concepts",
                "Develop a solution approach",
                "Solve and verify the result"
            ]

        # Explanation workflow
        elif category == "explanation":

            return [
                "Identify the main question",
                "Understand the underlying concept",
                "Identify relevant causes or factors",
                "Connect the information logically",
                "Formulate a clear explanation"
            ]

        # Planning workflow
        elif category == "planning":

            return [
                "Identify the main objective",
                "Determine the available resources",
                "Break the objective into smaller tasks",
                "Arrange tasks in a logical order",
                "Review the proposed plan"
            ]

        # Knowledge workflow
        elif category == "knowledge":

            return [
                "Identify the subject",
                "Determine the information required",
                "Retrieve relevant knowledge",
                "Organize the information",
                "Prepare a clear answer"
            ]

        # General workflow
        else:

            return [
                "Understand the input",
                "Identify the main objective",
                "Determine relevant information",
                "Develop a possible response",
                "Review the response"
            ]


if __name__ == "__main__":

    planner = Planner()

    print("===== RUSIAK ADAPTIVE PLANNER =====")
    print("Type 'exit' to stop.")

    while True:

        question = input("\nEnter a problem: ")

        if question.lower() == "exit":
            break

        plan = planner.create_plan(question)

        print("\nRUSIAK Reasoning Plan:")

        for number, step in enumerate(plan, 1):
            print(f"{number}. {step}")
