def calculator(a: float, b: float, operation: str):
    """
    Perform basic mathematical calculations.

    Supported operations:
    add, subtract, multiply, divide
    """

    if operation == "add":
        return a + b

    elif operation == "subtract":
        return a - b

    elif operation == "multiply":
        return a * b

    elif operation == "divide":

        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero.")

        return a / b

    else:
        raise ValueError(
            "Invalid operation. Choose add, subtract, multiply, or divide."
        )