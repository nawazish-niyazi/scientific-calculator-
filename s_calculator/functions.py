import math

class CalculatorLogic:
    def __init__(self):
        self.expression = ""
        self.is_degrees = True

    def toggle_mode(self):
        self.is_degrees = not self.is_degrees
        return "DEG" if self.is_degrees else "RAD"

    def append(self, char):
        self.expression += str(char)
        return self.expression

    def clear(self):
        self.expression = ""
        return self.expression

    def backspace(self):
        self.expression = self.expression[:-1]
        return self.expression

    def evaluate(self):
        if not self.expression:
            return ""
        
        try:
            # Auto-balance parentheses
            open_count = self.expression.count("(")
            close_count = self.expression.count(")")
            if open_count > close_count:
                self.expression += ")" * (open_count - close_count)
            
            # Replace user-friendly symbols
            safe_expression = self.expression.replace("×", "*").replace("÷", "/")
            safe_expression = safe_expression.replace("π", "math.pi").replace("e", "math.e")
            safe_expression = safe_expression.replace("−", "-")
            
            # Handle percentage: 10% -> (10/100)
            import re
            safe_expression = re.sub(r'(\d+(\.\d+)?)%', r'(\1/100)', safe_expression)
            
            # Handle factorial: 5! -> math.factorial(5)
            safe_expression = re.sub(r'(\d+)!', r'math.factorial(\1)', safe_expression)
            
            # Use ** for power
            safe_expression = safe_expression.replace("^", "**")

            # Handle Degrees vs Radians logic
            def wrap_deg(func):
                return lambda x: func(math.radians(x)) if self.is_degrees else func(x)
            
            def wrap_inv(func):
                return lambda x: math.degrees(func(x)) if self.is_degrees else func(x)

            allowed_names = {
                "math": math,
                "sin": wrap_deg(math.sin),
                "cos": wrap_deg(math.cos),
                "tan": wrap_deg(math.tan),
                "asin": wrap_inv(math.asin),
                "acos": wrap_inv(math.acos),
                "atan": wrap_inv(math.atan),
                "log": math.log10,
                "ln": math.log,
                "sqrt": math.sqrt,
                "abs": abs,
                "pow": pow,
                "exp": math.exp
            }
            
            # Use eval with restricted globals/locals
            result = eval(safe_expression, {"__builtins__": None}, allowed_names)
            
            # Format the result nicely
            if isinstance(result, float):
                if result.is_integer():
                    result = int(result)
                else:
                    # Round to 8 decimal places to prevent display overflow
                    result = round(result, 8)
            
            self.expression = str(result)
            return self.expression
        except ZeroDivisionError:
            self.expression = ""
            return "Divide by Zero Error"
        except Exception as e:
            self.expression = ""
            return "Invalid Input"

    def scientific_op(self, op_name, value):
        """Helper for direct scientific operations if needed"""
        try:
            val = float(value)
            if op_name == "sin":
                res = math.sin(math.radians(val))
            elif op_name == "cos":
                res = math.cos(math.radians(val))
            elif op_name == "tan":
                res = math.tan(math.radians(val))
            elif op_name == "log":
                res = math.log10(val)
            elif op_name == "ln":
                res = math.log(val)
            elif op_name == "sqrt":
                res = math.sqrt(val)
            elif op_name == "factorial":
                res = math.factorial(int(val))
            else:
                return value
            
            if isinstance(res, float) and res.is_integer():
                res = int(res)
            
            self.expression = str(res)
            return self.expression
        except Exception:
            return "Error"
