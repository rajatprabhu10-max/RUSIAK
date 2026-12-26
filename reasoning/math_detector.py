
import re


class MathDetector:

    def detect(self, question):

        text = question.lower().strip()

        # 1. Calculus
        if re.search(
            r"∫|∑|∏|∂|∞|\blim\b|"
            r"integrat(?:e|ion|ing)|derivative|differentiate|"
            r"\bd\s*/\s*d\s*[a-z]\b|"
            r"\bd\s*[a-z]\s*/\s*d\s*[a-z]\b",
            text
        ):
            return "calculus"

        # 2. Roots
        if re.search(r"√|∛|sqrt|cbrt", text):
            return "roots"

        # 3. Trigonometry
        if re.search(
            r"\b(sin|cos|tan|cot|sec|cosec|csc)\b|°",
            text
        ):
            return "trigonometry"

        # 4. Statistics
        if re.search(
            r"\b(mean|median|mode|variance|standard deviation|"
            r"probability|statistics)\b",
            text
        ):
            return "statistics"

        # 5. Linear algebra
        if re.search(
            r"\b(matrix|matrices|determinant|vector|eigenvalue|"
            r"eigenvector)\b",
            text
        ):
            return "linear_algebra"

        # 6. Fractions
        if re.search(r"\b\d+\s*/\s*\d+\b|fraction", text):
            return "fractions"

        # 7. Algebra
        if re.search(
            r"\b(algebra|polynomial|factorize|factorise)\b",
            text
        ):
            return "algebra"

        if re.search(r"\b\d+\s*[a-z]\s*[+\-=]", text):
            return "algebra"

        # 8. Equations and inequalities
        if re.search(r"=|≤|≥|≠|<|>", text):
            return "equations"

        # 9. Powers
        if re.search(r"\*\*|\^|[⁰¹²³⁴⁵⁶⁷⁸⁹]", text):
            return "powers"

        # 10. Basic arithmetic
        arithmetic = r"[\d\s().+\-*/×÷]+"

        if re.fullmatch(arithmetic, text) and re.search(r"\d", text):
            if re.search(r"[+\-*/×÷]", text):
                return "arithmetic"

        # 11. General mathematics
        if re.search(
            r"\b(mathematics|mathematical|geometry|arithmetic)\b",
            text
        ):
            return "mathematics"

        return None


if __name__ == "__main__":

    detector = MathDetector()

    print("===== RUSIAK MATH DETECTOR =====")
    print("Type 'exit' to stop.")

    while True:

        question = input("\nEnter expression: ")

        if question.lower() == "exit":
            break

        result = detector.detect(question)

        if result:
            print("Mathematics detected:", result)
        else:
            print("No mathematical pattern detected.")
