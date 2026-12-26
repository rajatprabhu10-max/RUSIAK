import re


class MathDetector:

    def detect(self, question):

        text = question.lower().strip()

        # 1. Arithmetic expressions
        arithmetic = r"[\d\s().+\-*/×÷^]+"

        if re.fullmatch(arithmetic, text) and re.search(r"\d", text):
            if re.search(r"[+\-*/×÷^]", text):
                return "arithmetic"

        # 2. Powers and exponentiation
        if re.search(r"\*\*|\^|[⁰¹²³⁴⁵⁶⁷⁸⁹]", text):
            return "powers"

        # 3. Roots
        if re.search(r"√|∛|sqrt|cbrt", text):
            return "roots"

        # 4. Fractions
        if re.search(r"\b\d+\s*/\s*\d+\b|fraction", text):
            return "fractions"

        # 5. Algebra
        if re.search(r"\b(algebra|polynomial|factorize|factorise)\b", text):
            return "algebra"

        if re.search(r"\b\d+\s*[a-z]\s*[+\-=]", text):
            return "algebra"

        # 6. Equations and inequalities
        if re.search(r"=|≤|≥|≠|<|>", text):
            return "equations"

        # 7. Trigonometry
        if re.search(
            r"\b(sin|cos|tan|cot|sec|cosec|csc)\b|°",
            text
        ):
            return "trigonometry"

        # 8. Calculus
        if re.search(
            r"∫|∑|∏|∂|∞|\blim\b|"
            r"integrat(?:e|ion)|derivative|differentiate",
            text
        ):
            return "calculus"

        # 9. Statistics
        if re.search(
            r"\b(mean|median|mode|variance|standard deviation|"
            r"probability|statistics)\b",
            text
        ):
            return "statistics"

        # 10. Linear algebra
        if re.search(
            r"\b(matrix|matrices|determinant|vector|eigenvalue|"
            r"eigenvector)\b",
            text
        ):
            return "linear_algebra"

        # 11. General mathematics topics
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
