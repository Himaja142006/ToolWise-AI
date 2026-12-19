import sys
from pathlib import Path

import streamlit as st

# Add the project root directory to Python's import path
PROJECT_ROOT = Path(__file__).resolve().parent.parent

sys.path.insert(0, str(PROJECT_ROOT))


# Import the AI agent
from agent.agent import agent

# Configure the Streamlit page
st.set_page_config(
    page_title="ToolWise AI",
    page_icon="🤖",
    layout="centered"
)


# Application title
st.title("🤖 ToolWise AI")

st.subheader("Your Intelligent AI Agent")

st.write(
    "Ask me anything! I can search the web, "
    "perform calculations, and answer general questions."
)


# User input
user_question = st.text_input(
    "Enter your question:",
    placeholder="Example: What is 25 multiplied by 48?"
)


# Process the question
if st.button("Submit"):

    if user_question.strip():

        with st.spinner("ToolWise AI is thinking..."):

            try:

                # Send the question to the agent
                response = agent.invoke(
                    {
                        "messages": [
                            {
                                "role": "user",
                                "content": user_question
                            }
                        ]
                    }
                )

                # Display execution trace
                st.subheader("Agent Execution Trace")

                for message in response["messages"]:

                    if getattr(message, "tool_calls", None):

                        for tool_call in message.tool_calls:

                            st.write(
                                "**Tool Used:**",
                                tool_call["name"]
                            )

                            st.write(
                                "**Tool Arguments:**",
                                tool_call["args"]
                            )

                    elif message.type == "tool":

                        st.success(
                            f"Tool executed: {message.name}"
                        )

                # Display final answer
                final_answer = response["messages"][-1].content

                st.subheader("Final Answer")

                if isinstance(final_answer, list):

                    for item in final_answer:

                        if item.get("type") == "text":

                            st.write(item["text"])

                else:

                    st.write(final_answer)

            except Exception as error:

                st.error(
                    f"Something went wrong: {error}"
                )

    else:

        st.warning("Please enter a question first.")