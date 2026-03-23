# tldrs: An AI-powered README Generator

`tldrs` is a command-line interface (CLI) tool that leverages Large Language Models (LLMs) to automatically generate professional and well-structured `README.md` files for your projects. It scans your project directory, collects relevant file content, and then uses an LLM to synthesize a comprehensive README.

## Features

*   **Automated README Generation**: Quickly generate a `README.md` file for any project directory.
*   **Intelligent File Scanning**: Scans project files, prioritizing configuration and entry-point files, while ignoring common development artifacts and large files.
*   **LLM Integration**: Seamlessly integrates with various LLM providers (Groq, Gemini, OpenAI, Anthropic) via LiteLLM.
*   **API Key Management**: Supports API keys via command-line arguments or environment variables.
*   **Token Budgeting**: Manages LLM token usage during file scanning to stay within model limits.
*   **Existing README Backup**: Automatically backs up any existing `README.md` file before generating a new one.
*   **Rich CLI Output**: Provides clear, color-coded feedback during the generation process.

## Tech Stack

*   **Python**: The core language for the application.
*   **Typer**: For building the robust and user-friendly command-line interface.
*   **Rich**: For beautiful and informative terminal output.
*   **LiteLLM**: A lightweight library for simplifying LLM API calls across multiple providers.
*   **Pathlib**: For object-oriented filesystem paths.

## Prerequisites

Before you begin, ensure you have the following installed:

*   **Python 3.8+**
*   An **API Key** for one of the supported LLM providers (e.g., Groq, Gemini, OpenAI, Anthropic).

## Installation

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/your-username/tldrs.git # Replace with actual repo URL
    cd tldrs
    ```

2.  **Create and activate a virtual environment**:
    ```bash
    python -m venv .venv
    source .venv/bin/activate  # On Windows: .venv\Scripts\activate
    ```

3.  **Install dependencies**:
    ```bash
    pip install typer rich litellm
    ```

## Usage

To generate a `README.md` file, navigate to your project directory (or specify a path) and run the `generate` command.

### Basic Usage

Generate a README for the current directory using the default model (Groq) and an API key from an environment variable:

```bash
# Ensure GROQ_API_KEY is set in your environment
export GROQ_API_KEY="your_groq_api_key_here"
python main.py generate .
```

### Specifying an API Key and Model

You can pass your API key directly and choose a specific model:

```bash
python main.py generate ./my_project --api-key sk-your-openai-key --model openai
```

**Supported Models (via `--model` flag):**

*   `groq` (default): `groq/llama-3.3-70b-versatile`
*   `gemini`: `gemini/gemini-2.5-flash`
*   `openai`: `gpt-4o`
*   `anthropic`: `claude-3-5-sonnet-20241022`

**Environment Variables for API Keys:**

It's recommended to set your API keys as environment variables:

*   `GROQ_API_KEY`
*   `GEMINI_API_KEY`
*   `OPENAI_API_KEY`
*   `ANTHROPIC_API_KEY`

The CLI will automatically detect the correct environment variable based on the chosen model.

## Project Structure

```
.
├── main.py             # Main CLI application entry point
├── llm.py              # Handles LLM interactions, prompt building, and README saving
├── scanner.py          # Scans the project directory for relevant files
├── README.md           # This file (or the generated one)
└── README.md.bak       # Backup of a previous README.md (if generated)
```

## License

This project is licensed under the MIT License - see the LICENSE file for details.