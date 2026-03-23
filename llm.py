import os 
from pathlib import Path
from litellm import completion
from rich.console import Console

console = Console()


supported_models = {
    "groq":      "groq/llama-3.3-70b-versatile",    
    "gemini":    "gemini/gemini-2.5-flash",          
    "openai":    "gpt-4o",                           
    "anthropic": "claude-3-5-sonnet-20241022", 
}

Default_model = "gemini/gemini-2.5-flash"


def build_prompt(files: dict[str, str]) -> str:

    files_block = ""
    for filepath, content in files.items():
        files_block += f"\n\n### File: {filepath}\n```\n{content}\n```"

    prompt = f"""You are a technical documentation expert.

Analyze the following project files and generate a professional, well-structured README.md file.

The README must include:
1. Project name and a one-line description
2. Features list
3. Tech stack / Built With
4. Prerequisites
5. Installation steps
6. Usage / How to run
7. Project structure (the folder layout)
8. License (assume MIT if not specified)

Be concise, clear, and write like a senior engineer.
Use proper Markdown formatting throughout.

Here are the project files:
{files_block}

Now generate the complete README.md:"""

    return prompt


def call_llm(prompt: str, api_key: str | None = None, model: str= Default_model) -> str:
    Env_var_map = {
        "groq":      "GROQ_API_KEY",
        "gemini":    "GEMINI_API_KEY",
        "gpt":       "OPENAI_API_KEY",
        "openai":    "OPENAI_API_KEY",
        "claude":    "ANTHROPIC_API_KEY",
        "anthropic": "ANTHROPIC_API_KEY",
    }

    actual_model_string = supported_models.get(model.lower(), Default_model)

    provider_prefix = actual_model_string.split("/")[0] if "/" in model else model.split("-")[0]
    expected_env_var = Env_var_map.get(provider_prefix.lower(),"LLM_API_KEY")


    if api_key:
        os.environ[expected_env_var] = api_key

    if not os.environ.get(expected_env_var):
        console.print(f"[bold red]Error:[/bold red] No API key found for [yellow]{model}[/yellow].")
        console.print(f"Either pass [yellow]--api-key[/yellow] or set "
                      f"[yellow]{expected_env_var}[/yellow] as an environment variable.")
        raise SystemExit(1)

    console.print(f"[cyan]Sending to LLM ([bold]{model}[/bold])...[/cyan]")

    response = completion(
        model=actual_model_string,
        messages=[
            {
                "role": "system",
                "content": "You are a technical documentation expert who writes clean,professional README files."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3,
        max_tokens=4096,
    )

    readme_text = response.choices[0].message.content
    return readme_text


def save_readme(content: str, project_path: Path) -> Path:
    output_path = project_path / "README.md"
    backup_path = project_path / "README.md.bak"

    if output_path.exists():
        output_path.rename(backup_path)
        console.print(f"[yellow]⚠ Existing README backed up →[/yellow] {backup_path}")

    output_path.write_text(content, encoding="utf-8")
    console.print(f"[bold green]✔ README.md saved →[/bold green] {output_path}\n")

    return output_path