import ast
import operator


class MathSolver:

    def __init__(self):

        self.operators = {
            ast.Add: operator.add,
            ast.Sub: operator.sub,
            ast.Mult: operator.mul,
            ast.Div: operator.truediv,
            ast.Pow: operator.pow,
            ast.Mod: operator.mod
        }

    def calculate(self, expression):

        try:
            expression = expression.strip()
            expression = expression.replace("^", "**")
            expression = expression.replace("×", "*")
            expression = expression.replace("÷", "/")

            tree = ast.parse(expression, mode="eval")

            result = self._evaluate(tree.body)

            return {
                "success": True,
                "result": result
            }

        except ZeroDivisionError:
            return {
                "success": False,
                "error": "Division by zero is not allowed."
            }

        except (ValueError, TypeError, SyntaxError, OverflowError):
            return {
                "success": False,
                "error": "Invalid or unsupported mathematical expression."
            }

    def _evaluate(self, node):

        if isinstance(node, ast.Constant):

            if type(node.value) not in (int, float):
                raise ValueError("Only numbers are allowed.")

            return node.value

        if isinstance(node, ast.BinOp):

            operation = self.operators.get(type(node.op))

            if operation is None:
                raise ValueError("Unsupported operator.")

            left = self._evaluate(node.left)
            right = self._evaluate(node.right)

            if isinstance(node.op, ast.Pow):
                if abs(right) > 100:
                    raise ValueError("Exponent is too large.")

            return operation(left, right)

        if isinstance(node, ast.UnaryOp):

            value = self._evaluate(node.operand)

            if isinstance(node.op, ast.USub):
                return -value

            if isinstance(node.op, ast.UAdd):
                return value

        raise ValueError("Unsupported expression.")


if __name__ == "__main__":

    solver = MathSolver()

    print("===== RUSIAK MATH SOLVER =====")
    print("Type 'exit' to stop.")

    while True:

        expression = input("\nEnter expression: ")

        if expression.lower() == "exit":
            break

        result = solver.calculate(expression)

        if result["success"]:
            print("Answer:", result["result"])
        else:
            print("Error:", result["error"])
