# AI Coding Agent

A command-line AI coding agent built with Python. It uses OpenRouter to answer requests and can inspect, run, and edit files in a designated working directory. Project from Boot.dev.

## Requirements

- Python 3.13 or newer
- [uv](https://docs.astral.sh/uv/)
- An OpenRouter API key

## Setup

Install the project dependencies:

```bash
uv sync
```

Create a `.env` file in the project root and add your API key:

```dotenv
OPENROUTER_API_KEY=your_openrouter_api_key
```

Keep your `.env` file private; do not commit your API key.

## Usage

Pass a request in quotes:

```bash
uv run main.py "What files are in the current working directory?"
```

Show tool calls, tool results, and token usage with `--verbose`:

```bash
uv run main.py "Read pkg/calculator.py" --verbose
```

## Available tools

The agent can:

- **List** files and directories, including their sizes and directory status.
- **Read** file contents, up to 10,000 characters.
- **Run** Python files with optional arguments. Execution has a 30-second timeout.
- **Write** or **overwrite** files, creating parent directories when needed.

The tool working directory is for now set to `calculator/`. Tool paths must be relative to that directory, so use `.` to refer to it. Paths that resolve outside it are rejected. Because the agent can run and write code, limit its access to only spaces you are fine with it having access to.

## How it works

The agent sends the system prompt and your request to OpenRouter using the `openrouter/free` model route. If the model requests a tool, the program runs it, adds the result to the conversation, and asks the model to continue. The loop allows up to 20 model responses; it stops when the model returns a final response or reports an iteration-limit error.
