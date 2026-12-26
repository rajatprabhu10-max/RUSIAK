
from reasoning.math_detector import MathDetector


class Classifier:

    def __init__(self):
        self.math_detector = MathDetector()

    def classify(self, question):

        question = question.lower().strip()

        # 1. Use the dedicated Math Detector
        math_category = self.math_detector.detect(question)

        if math_category:
            return math_category

        # 2. Mathematical keywords
        math_words = [
            "calculate", "solve", "multiply",
            "divide", "addition", "subtract",
            "plus", "minus"
        ]

        if any(word in question for word in math_words):
            return "mathematics"

        # 3. Explanation questions
        explanation_words = [
            "why", "how does", "how do",
            "explain", "reason"
        ]

        if any(word in question for word in explanation_words):
            return "explanation"

        # 4. Planning requests
        planning_words = [
            "plan", "schedule", "timetable",
            "organize", "strategy"
        ]

        if any(word in question for word in planning_words):
            return "planning"

        # 5. Knowledge questions
        knowledge_words = [
            "what is", "who is", "define",
            "when was", "where is"
        ]

        if any(word in question for word in knowledge_words):
            return "knowledge"

        return "general"


if __name__ == "__main__":

    classifier = Classifier()

    print("===== RUSIAK CLASSIFIER =====")
    print("Type 'exit' to stop.")

    while True:

        question = input("\nEnter a question: ")

        if question.lower() == "exit":
            break

        category = classifier.classify(question)

        print("Detected category:", category)
