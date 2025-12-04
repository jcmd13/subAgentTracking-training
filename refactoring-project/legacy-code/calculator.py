"""
Legacy Calculator - Monolithic, poorly organized code

This is intentionally messy code for refactoring practice.
Issues: no separation of concerns, poor error handling, no type hints
"""

class Calculator:
    def __init__(self):
        self.history = []
        self.memory = 0

    def calculate(self, expression):
        # Huge monolithic function that does everything!
        result = None
        parts = expression.split()

        if len(parts) == 3:
            num1 = parts[0]
            op = parts[1]
            num2 = parts[2]

            # Convert to numbers
            try:
                n1 = float(num1)
            except:
                return "Error: Invalid number"

            try:
                n2 = float(num2)
            except:
                return "Error: Invalid number"

            # Perform operation
            if op == "+":
                result = n1 + n2
            elif op == "-":
                result = n1 - n2
            elif op == "*":
                result = n1 * n2
            elif op == "/":
                if n2 == 0:
                    return "Error: Division by zero"
                result = n1 / n2
            elif op == "^":
                result = n1 ** n2
            elif op == "%":
                result = n1 % n2
            else:
                return "Error: Unknown operator"

            # Format result
            if result == int(result):
                formatted = str(int(result))
            else:
                formatted = str(round(result, 6))

            # Save to history
            self.history.append(f"{expression} = {formatted}")

            # Limit history
            if len(self.history) > 100:
                self.history = self.history[-100:]

            return formatted
        else:
            # Maybe it's a special command?
            if expression == "history":
                return "\n".join(self.history) if self.history else "No history"
            elif expression == "clear":
                self.history = []
                return "History cleared"
            elif expression.startswith("mem"):
                parts = expression.split()
                if len(parts) == 2:
                    if parts[1] == "clear":
                        self.memory = 0
                        return "Memory cleared"
                    else:
                        try:
                            self.memory = float(parts[1])
                            return f"Memory set to {self.memory}"
                        except:
                            return "Error: Invalid number"
                else:
                    return f"Memory: {self.memory}"
            else:
                return "Error: Invalid expression format. Use: num1 op num2"

    def get_history(self):
        return self.history

    def clear_history(self):
        self.history = []

# Global instance (bad practice!)
calc = Calculator()

def process_input(user_input):
    """Process user input and return result."""
    # No validation!
    return calc.calculate(user_input)

if __name__ == "__main__":
    print("Simple Calculator")
    print("Enter expressions like: 5 + 3")
    print("Commands: history, clear, mem [value], mem clear")
    print("Type 'quit' to exit")

    while True:
        inp = input("\n> ")
        if inp.lower() == "quit":
            break
        result = process_input(inp)
        print(result)
