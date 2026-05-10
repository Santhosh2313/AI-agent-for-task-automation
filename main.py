import os
import json
import uuid
from datetime import datetime
from agent.core import agent_executor
from langchain_core.messages import HumanMessage, AIMessage, ToolMessage

def format_message(msg):
    """Format message for logging."""
    if isinstance(msg, HumanMessage):
        return {"role": "user", "content": msg.content}
    elif isinstance(msg, AIMessage):
        data = {"role": "assistant", "content": msg.content}
        if msg.tool_calls:
            data["tool_calls"] = msg.tool_calls
        return data
    elif isinstance(msg, ToolMessage):
        return {"role": "tool", "tool_name": msg.name, "content": msg.content, "tool_call_id": msg.tool_call_id}
    return str(msg)

def main():
    print("=== Autonomous AI Agent CLI ===")
    goal = input("\nEnter your goal: ")
    
    if not goal.strip():
        print("Goal cannot be empty.")
        return

    print(f"\n[System] Starting agent to achieve: {goal}\n")
    
    session_messages = []
    run_id = str(uuid.uuid4())[:8]
    
    # Run the agent and stream updates to show progress
    try:
        for chunk in agent_executor.stream({"messages": [HumanMessage(content=goal)]}, stream_mode="values"):
            if "messages" in chunk:
                last_msg = chunk["messages"][-1]
                
                # Visual feedback for the user
                if isinstance(last_msg, AIMessage):
                    if last_msg.tool_calls:
                        for tc in last_msg.tool_calls:
                            print(f"[Agent] Calling tool: {tc['name']} with args: {tc['args']}")
                    elif last_msg.content:
                        print(f"\n[Agent] Final Answer: {last_msg.content}")
                elif isinstance(last_msg, ToolMessage):
                    print(f"[System] Tool Output: {last_msg.content[:200]}..." if len(last_msg.content) > 200 else f"[System] Tool Output: {last_msg.content}")
                
                session_messages.append(last_msg)

        # Logging
        log_data = {
            "run_id": run_id,
            "timestamp": datetime.now().isoformat(),
            "goal": goal,
            "messages": [format_message(m) for m in session_messages]
        }
        
        log_filename = f"runs/session_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{run_id}.json"
        os.makedirs("runs", exist_ok=True)
        with open(log_filename, "w") as f:
            json.dump(log_data, f, indent=2)
            
        print(f"\n[System] Session logged to {log_filename}")

    except Exception as e:
        print(f"\n[Error] An error occurred: {e}")

if __name__ == "__main__":
    main()
