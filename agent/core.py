import os
from typing import TypedDict, Annotated, List, Union
from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import BaseMessage, HumanMessage, ToolMessage
from langgraph.graph import StateGraph, END
from langgraph.prebuilt import ToolNode
from agent.tools import tools

load_dotenv()

# Define the state structure
class AgentState(TypedDict):
    messages: Annotated[List[BaseMessage], "The messages in the conversation"]

# Initialize the model
llm = ChatGoogleGenerativeAI(
    model="gemini-1.5-flash",
    temperature=0,
)

# Bind tools to the model
llm_with_tools = llm.bind_tools(tools)

# Define the node that calls the model
def call_model(state: AgentState):
    messages = state["messages"]
    response = llm_with_tools.invoke(messages)
    return {"messages": [response]}

# Define the function that determines whether to continue or not
def should_continue(state: AgentState):
    last_message = state["messages"][-1]
    if last_message.tool_calls:
        return "tools"
    return END

# Build the graph
workflow = StateGraph(AgentState)

# Add nodes
workflow.add_node("agent", call_model)
workflow.add_node("tools", ToolNode(tools))

# Set entry point
workflow.set_entry_point("agent")

# Add edges
workflow.add_conditional_edges(
    "agent",
    should_continue,
)
workflow.add_edge("tools", "agent")

# Compile the graph
agent_executor = workflow.compile()

def run_agent(goal: str):
    """Run the agent with a given goal and return the full message history."""
    initial_state = {
        "messages": [HumanMessage(content=goal)]
    }
    
    # We use stream to get updates, but for simplicity here we just run it to completion
    final_state = agent_executor.invoke(initial_state)
    return final_state["messages"]
