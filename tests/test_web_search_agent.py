from agent.agent import agent

print("\nTOOLWISE AI - WEB SEARCH AGENT TEST")
print("-----------------------------------")

# A question that requires current information
question = "What are the latest developments in Generative AI? Search the web and summarize the important developments."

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

print("\nAGENT EXECUTION TRACE")
print("---------------------")

# Display tool execution information
for message in response["messages"]:

    # Check whether the agent called a tool
    if getattr(message, "tool_calls", None):

        for tool_call in message.tool_calls:
            print("\nTool Used:", tool_call["name"])
            print("Tool Arguments:", tool_call["args"])

    # Display tool execution results
    elif message.type == "tool":

        print("\nTool Execution Completed!")
        print("Tool Name:", message.name)

# Extract the final answer
final_answer = response["messages"][-1].content

print("\nFINAL ANSWER")
print("------------")

if isinstance(final_answer, list):

    for item in final_answer:

        if item.get("type") == "text":
            print(item["text"])

else:
    print(final_answer)


print("\n-----------------------------------")
print("Web search agent test completed!")