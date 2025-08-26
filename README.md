# gemini-agent

A simple agent that uses the Gemini API to generate content based on a prompt, potentially using external tools.

## Prerequisites

*   Python 3.6+
*   A Google Gemini API key.  Set this in your environment as `GEMINI_API_KEY`.

## Installation

```bash
pip install google-generativeai python-dotenv omegaconf click
```

## Configuration

The agent uses a configuration file `conf/config.yaml` to define the system prompt and other settings.  The default configuration is:

```yaml
character_limit: 10000
system_prompt: |
  You are a helpful AI coding agent.

  When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

  - List files and directories
  - Read file contents
  - Execute Python files with optional arguments
  - Write or overwrite files
  - Remove files

  All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
```

## Usage

```bash
python main.py "Your prompt here" --verbose
```

## Flags

*   `prompt`: The prompt to send to the Gemini API. This is a required argument.
*   `--verbose`:  If included, prints detailed information about the interaction, including the full message history and token counts.

## Expected Files

*   `conf/config.yaml`: Configuration file for the agent.
*   `tools.py`: This file is expected to contain the definitions of the tools that the agent can use.  **This file is currently missing.**

