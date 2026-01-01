from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage
from langchain_tools import add_numbers


llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0,
)

# Bind MCP-backed tool
llm_with_tools = llm.bind_tools([add_numbers])

messages = [
    HumanMessage(content="What is 23 + 19?")
]

response = llm_with_tools.invoke(messages)

# Execute tool calls correctly
if response.tool_calls:
    for call in response.tool_calls:
        if call["name"] == add_numbers.name:
            result = add_numbers.invoke(call["args"])
            print("\nFinal Output:")
            print(result)
