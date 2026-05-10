# Autonomous AI Agent

This is an autonomous AI agent built with LangGraph, capable of web browsing, code execution, and file management.

## Features
- **Web Search**: Uses DuckDuckGo to find information.
- **Python Execution**: Runs Python code snippets to solve problems or process data.
- **File I/O**: Reads and writes files in the local workspace.
- **LangGraph Orchestration**: Uses a state-based graph to manage agent logic and tool calls.
- **Session Logging**: Automatically saves each session as a JSON file in the `runs/` folder.

## Setup

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Set up Environment Variables**:
   Create a `.env` file in the root directory and add your Google Gemini API key:
   ```env
   GOOGLE_API_KEY=your_gemini_api_key_here
   ```

## Usage

Run the CLI entry point:
```bash
python main.py
```

### Example Task
When prompted for a goal, you can try:
> "Search for the current price of Bitcoin, then write a short report to a file named 'crypto_report.txt'."

## Project Structure
```text
task-agent/
├── agent/
│   ├── core.py      # LangGraph workflow and agent loop
│   └── tools.py     # Tool definitions (search, exec, file io)
├── runs/            # JSON logs for each agent session
├── main.py          # CLI entry point and session logger
├── requirements.txt # Python dependencies
└── README.md        # Project documentation
```
