from agent.agent import agent

print("\nTOOLWISE AI - MULTI-STEP REASONING TEST")
print("---------------------------------------")

question = """
Search the web for the population of Hyderabad, India.

Then calculate what 15% of that population would be.
Use the calculator for the calculation.
"""

print("\nUser:", question)

# Invoke the agent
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

# Display tool calls and their results
for message in response["messages"]:

    if getattr(message, "tool_calls", None):

        for tool_call in message.tool_calls:
            print("\nTool Used:", tool_call["name"])
            print("Arguments:", tool_call["args"])

    elif message.type == "tool":

        print("\nTool Execution Completed!")
        print("Tool Name:", message.name)


# Display final answer
final_answer = response["messages"][-1].content

print("\nFINAL ANSWER")
print("------------")

if isinstance(final_answer, list):

    for item in final_answer:

        if item.get("type") == "text":
            print(item["text"])

else:
    print(final_answer)


print("\n---------------------------------------")
print("Multi-step reasoning test completed!")