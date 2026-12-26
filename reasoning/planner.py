class Planner:

    def __init__(self):
        self.steps = []

    def create_plan(self, problem):

        self.steps = []

        if not problem.strip():
            return ["No problem provided."]

        self.steps.append(
            "Understand the problem"
        )

        self.steps.append(
            "Identify the available information"
        )

        self.steps.append(
            "Determine what needs to be solved"
        )

        self.steps.append(
            "Develop a possible solution"
        )

        self.steps.append(
            "Verify the solution"
        )

        return self.steps


if __name__ == "__main__":

    planner = Planner()

    question = input("Enter a problem: ")

    plan = planner.create_plan(question)

    print("\nRUSIAK Planning Process:")

    for number, step in enumerate(plan, 1):
        print(f"{number}. {step}")
