import os
import subprocess
from typing import Annotated
from langchain_core.tools import tool
from duckduckgo_search import DDGS

@tool
def web_search(query: str) -> str:
    """Search the web for information using DuckDuckGo."""
    with DDGS() as ddgs:
        results = list(ddgs.text(query, max_results=5))
        if not results:
            return "No results found."
        return "\n\n".join([f"Title: {r['title']}\nLink: {r['href']}\nSnippet: {r['body']}" for r in results])

@tool
def execute_python(code: str) -> str:
    """Execute python code and return the output. Use this for complex calculations or data processing."""
    try:
        # Wrap code to capture output if it's just an expression
        result = subprocess.run(
            ["python", "-c", code],
            capture_output=True,
            text=True,
            timeout=30
        )
        if result.returncode == 0:
            return result.stdout if result.stdout else "Success (no output)"
        else:
            return f"Error: {result.stderr}"
    except Exception as e:
        return f"Execution failed: {str(e)}"

@tool
def write_file(filename: str, content: str) -> str:
    """Write content to a file. Overwrites if file exists."""
    try:
        # Ensure we don't write outside the workspace for safety in this demo
        # But for an 'autonomous agent' we might allow it. 
        # Let's keep it simple.
        os.makedirs(os.path.dirname(filename), exist_ok=True) if os.path.dirname(filename) else None
        with open(filename, "w", encoding="utf-8") as f:
            f.write(content)
        return f"Successfully wrote to {filename}"
    except Exception as e:
        return f"Failed to write file: {str(e)}"

@tool
def read_file(filename: str) -> str:
    """Read content from a file."""
    try:
        if not os.path.exists(filename):
            return f"Error: File {filename} does not exist."
        with open(filename, "r", encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        return f"Failed to read file: {str(e)}"

# Export list of tools
tools = [web_search, execute_python, write_file, read_file]
