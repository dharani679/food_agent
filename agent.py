
import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from tools import search_menu, check_availability

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0
)
tools = [
    search_menu,
    check_availability
]

llm_with_tools = llm.bind_tools(tools)
def run_agent(user_query):
    messages = [
        (
            "system",
            """
            You are a food ordering business assistant.
            You can search the restaurant menu and check food availability.
            Use the available tools whenever necessary.
            Do not invent food prices or availability.
            """
        ),
        ("human", user_query)
    ]
    response = llm_with_tools.invoke(messages)
    print("Gemini response:", response.content)
    if response.tool_calls:
        for tool_call in response.tool_calls:
            print("Selected tool:", tool_call["name"])
            print("Arguments:", tool_call["args"])
            selected_tool = next(
                tool for tool in tools
                if tool.name == tool_call["name"]
            )
            tool_result = selected_tool.invoke(
                tool_call["args"]
            )
            print("Tool result:", tool_result)
            messages.append(response)
            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": tool_call["id"],
                    "name": tool_call["name"],
                    "content": str(tool_result)
                }
            )
        final_response = llm_with_tools.invoke(messages)
        print("Final answer:", final_response.content)
    else:
        print("Final answer:", response.content)

if __name__ == "__main__":
    user_query = input("What would you like to order? ")
    run_agent(user_query)
