from langchain.tools import tool

from tools.calculator import calculator


@tool
def calculator_tool(
    a: float,
    b: float,
    operation: str
):
    """
    Perform mathematical calculations.

    Use this tool for addition, subtraction,
    multiplication, and division.

    Supported operations:
    add, subtract, multiply, divide.
    """

    try:

        return calculator(a, b, operation)

    except ZeroDivisionError:

        return "Error: Cannot divide by zero."

    except ValueError as error:

        return f"Calculation error: {error}"

    except Exception as error:

        return f"Unexpected calculator error: {error}"