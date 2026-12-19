from tools.calculator_tool import calculator_tool
from tools.web_search_tool import web_search_tool

print("LANGCHAIN TOOLS - TESTING")
print("-------------------------")

# Display Calculator Tool information
print("\nCalculator Tool:")
print("Name:", calculator_tool.name)
print("Description:", calculator_tool.description)
print("Arguments:", calculator_tool.args)

# Display Web Search Tool information
print("\nWeb Search Tool:")
print("Name:", web_search_tool.name)
print("Description:", web_search_tool.description)
print("Arguments:", web_search_tool.args)

print("\n-------------------------")
print("Both LangChain Tools are registered successfully!")