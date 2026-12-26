
import re


class Classifier:

    def classify(self, question):

        question = question.lower().strip()

        # Detect direct mathematical expressions
        math_expression = r"\d+(?:\.\d+)?\s*[\+\-\*/×÷]\s*\d+(?:\.\d+)?"

        if re.fullmatch(math_expression, question):
            return "mathematics"

        # Mathematical keywords
        math_words = [
            "calculate", "solve", "multiply",
            "divide", "addition", "subtract",
            "plus", "minus"
        ]

        if any(word in question for word in math_words):
            return "mathematics"

        # Explanation questions
        explanation_words = [
            "why", "how does", "how do",
            "explain", "reason"
        ]

        if any(word in question for word in explanation_words):
            return "explanation"

        # Planning requests
        planning_words = [
            "plan", "schedule", "timetable",
            "organize", "strategy"
        ]

        if any(word in question for word in planning_words):
            return "planning"

        # Knowledge questions
        knowledge_words = [
            "what is", "who is", "define",
            "when was", "where is"
        ]

        if any(word in question for word in knowledge_words):
            return "knowledge"

        return "general"


if __name__ == "__main__":

    classifier = Classifier()

    while True:

        question = input("\nEnter a question (exit to stop): ")

        if question.lower() == "exit":
            break

        category = classifier.classify(question)

        print("Detected category:", category)
