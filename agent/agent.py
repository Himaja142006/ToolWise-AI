import os

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI

from tools.calculator_tool import calculator_tool
from tools.web_search_tool import web_search_tool

# Load environment variables
load_dotenv()


# Get Gemini API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found in .env file.")


# Initialize Gemini model
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    api_key=api_key,
    temperature=0
)


# Register available tools
tools = [
    calculator_tool,
    web_search_tool
]


# Create the AI Agent
agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt="""
    You are ToolWise AI, an intelligent AI assistant.

    Your responsibilities:

    1. Answer general questions clearly and accurately.
    2. Use the calculator tool whenever mathematical
       calculations are required.
    3. Use the web search tool whenever the user asks
       for current or recent information.
    4. Decide independently whether a tool is necessary.
    5. You may use multiple tools when a task requires them.
    6. Never invent tool results.
    7. Provide a clear and understandable final answer.
    """
)


print("ToolWise AI Agent initialized successfully!")