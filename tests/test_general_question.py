from agent.agent import agent

print("\nTOOLWISE AI - GENERAL QUESTION TEST")
print("-----------------------------------")

# A question that does not require any tools
question = "Explain what Artificial Intelligence is in simple terms."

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

# Extract the final response
final_answer = response["messages"][-1].content

# Display the answer
if isinstance(final_answer, list):
    for item in final_answer:
        if item.get("type") == "text":
            print("\nAgent:", item["text"])
else:
    print("\nAgent:", final_answer)

print("\n-----------------------------------")
print("General question test completed!")