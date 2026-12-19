from unittest.mock import patch

from tools.calculator_tool import calculator_tool
from tools.web_search_tool import web_search_tool

print("\nTOOLWISE AI - ERROR HANDLING TEST")
print("---------------------------------")


# Test 1: Calculator division by zero
print("\nTEST 1: Calculator Error")

calculator_result = calculator_tool.invoke(
    {
        "a": 25,
        "b": 0,
        "operation": "divide"
    }
)

print("Calculator Result:", calculator_result)


# Test 2: Web Search unexpected error
print("\nTEST 2: Web Search Error")

with patch(
    "tools.web_search_tool.web_search",
    side_effect=RuntimeError("Simulated network error")
):

    search_result = web_search_tool.invoke(
        {
            "query": "Latest developments in AI"
        }
    )

print("Web Search Result:", search_result)


print("\n---------------------------------")
print("Error handling tests completed!")