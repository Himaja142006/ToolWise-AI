# ToolWise AI – An Intelligent AI Agent

ToolWise AI is an intelligent AI-powered assistant built using Python, LangChain, and Google Gemini. It can independently decide when to use external tools to answer user queries, perform mathematical calculations, and retrieve current information from the web.

The application demonstrates tool integration, autonomous tool selection, multi-step reasoning, and error handling through an interactive Streamlit interface.

## Features

- **Intelligent Tool Selection:** Automatically determines when a tool is required to answer a user's question.
- **Calculator:** Performs addition, subtraction, multiplication, and division.
- **Web Search:** Retrieves current information from the internet using Tavily.
- **Multi-Step Reasoning:** Can use multiple tools sequentially to complete complex tasks.
- **Execution Traces:** Displays the tools used, their arguments, and execution status.
- **Error Handling:** Handles calculator and web search errors gracefully.
- **Interactive Interface:** Provides a simple web interface using Streamlit.

## Technologies Used

- Python
- LangChain
- Google Gemini
- Tavily Search API
- Streamlit
- python-dotenv

## Project Structure

```text
LangChain-Agents/
│
├── agent/
│   └── agent.py
│
├── app/
│   └── main.py
│
├── tools/
│   ├── calculator.py
│   ├── calculator_tool.py
│   ├── web_search.py
│   ├── web_search_tool.py
│   └── __init__.py
│
├── tests/
│   ├── test_calculator.py
│   ├── test_web_search.py
│   ├── test_langchain_tools.py
│   ├── test_agent.py
│   ├── test_general_question.py
│   ├── test_web_search_agent.py
│   ├── test_multi_step_agent.py
│   └── test_error_handling.py
│
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone <your-github-repository-url>
cd LangChain-Agents
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API Keys

Create a `.env` file in the project root directory.

Add your API keys:

```env
GEMINI_API_KEY=your_gemini_api_key
TAVILY_API_KEY=your_tavily_api_key
```

Obtain API keys from:

- Google AI Studio: https://aistudio.google.com/
- Tavily: https://tavily.com/

### 5. Run the Application

```bash
streamlit run app/main.py
```

Open the local URL displayed in your terminal, usually:

```text
http://localhost:8501
```

## Testing

The project includes individual tests for tools, agent behaviour, multi-step reasoning, and error handling.

Run tests from the project root using:

```bash
python -m tests.test_calculator
```

```bash
python -m tests.test_web_search
```

```bash
python -m tests.test_langchain_tools
```

```bash
python -m tests.test_agent
```

```bash
python -m tests.test_general_question
```

```bash
python -m tests.test_web_search_agent
```

```bash
python -m tests.test_multi_step_agent
```

```bash
python -m tests.test_error_handling
```

## Example Use Cases

**1. Mathematical Calculation**

User: What is 125 multiplied by 48?

Tool Used: Calculator

Result: 6,000

**2. Web Search**

User: Search the web for the latest developments in Generative AI.

Tool Used: Web Search

Result: Retrieves and summarizes relevant information.

**3. Multi-Step Reasoning**

User: Search the web for the population of Hyderabad, India. Then calculate 15% of that population.

Tools Used:
1. Web Search – Retrieves population information.
2. Calculator – Calculates 15% of the retrieved population.

## Project Objective

The objective of ToolWise AI is to demonstrate how an intelligent AI agent can combine a language model with external tools to independently select and execute appropriate actions, handle multi-step tasks, and provide useful responses through an interactive interface.

---

**Developed as part of the Valentius Kryptix AI/GenAI Internship.**