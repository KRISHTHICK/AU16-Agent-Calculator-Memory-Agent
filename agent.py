import re

class CalculatorTool:
    """A simple tool to evaluate arithmetic expressions safely."""

    def run(self, expression: str):
        try:
            # Allow only digits and operators
            safe_expr = re.sub(r"[^0-9+\\-*/(). ]", "", expression)
            result = eval(safe_expr, {"__builtins__": {}})
            return result
        except Exception as e:
            return f"Error: {e}"

class SimpleAgent:
    def __init__(self):
        self.calculator = CalculatorTool()
        self.memory = []

    def run(self, query: str):
        # Save user input in memory
        self.memory.append(f"USER: {query}")

        # Use calculator tool
        result = self.calculator.run(query)

        # Save assistant response
        response = f"The result is {result}"
        self.memory.append(f"AGENT: {response}")
        return response
