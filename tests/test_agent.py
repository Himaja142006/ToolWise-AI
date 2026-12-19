from agent.agent import agent

print("\nTOOLWISE AI - AGENT TEST")
print("-------------------------")

# Question for the AI agent
question = "What is 125 multiplied by 48?"

print("\nUser:", question)

# Send the question to the agent
response = agent.invoke(
    {
        "messages": [
            {
                "role": "user",
                "content": question
            }
        ]
    }
)

# Extract and display the final response
final_answer = response["messages"][-1].content

print("\nAgent:", final_answer)

print("\n-------------------------")
print("Agent test completed!")