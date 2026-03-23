import typer
from pathlib import Path
from rich.console import Console

from scanner import scan_directory
from llm import build_prompt, call_llm, save_readme, Default_model

app = typer.Typer(help="tldrs: An AI-powered README generator.")
console = Console()  

@app.command()
def generate(
    path: Path = typer.Argument(
        ".",
        help="The path to the project directory."
    ),
    api_key: str = typer.Option(
        None,
        "--api-key",
        help="Your LLM API Key (optional if set in environment)"
    ),
    model: str = typer.Option(
        Default_model,
        "--model",
        "-m",
        help="LiteLLM model string to use"
    ),
):  
    console.print("[bold cyan]Welcome to tldrs![/bold cyan] 🚀")  
    console.print(f"Target directory: [bold yellow]{path.resolve()}[/bold yellow]\n")
    console.print(f"Model            : [bold yellow]{model}[/bold yellow]\n")

    if not path.exists():
        console.print(f"[bold red]Error:[/bold red] The path '{path}' does not exist.")
        raise typer.Exit(code=1)

    if not path.is_dir():  
        console.print(f"[bold red]Error:[/bold red] The path '{path}' is a file, not a directory.")
        raise typer.Exit(code=1)

    console.print("[bold green] Path validated successfully![/bold green] Ready to scan.")

    console.print("[bold white]Step 2 — Scanning project files...[/bold white]")
    files = scan_directory(path)

    console.print("[bold white]Step 3 — Building AI context...[/bold white]")
    prompt = build_prompt(files)

    console.print("[bold white]Step 4 — Generating README (this might take a moment)...[/bold white]")
    try:
        readme = call_llm(prompt, api_key=api_key, model=model) 
    except Exception as e:
        console.print(f"[bold red]API Error:[/bold red] {e}")
        raise typer.Exit(code=1)

    console.print("[bold white]Step 5 — Saving README.md...[/bold white]")
    save_readme(readme, path)

    console.print("[bold cyan]All done![/bold cyan] Your README.md is ready. \n")

    if not files:
        console.print("[bold red]Error:[/bold red] No readable files found in the directory.")
        raise typer.Exit(code=1)
 
    console.print(f"[bold green]✔ Scan complete. {len(files)} files collected.[/bold green]\n")

    console.print("[bold white]Step 5 — Saving README.md...[/bold white]")
 
    save_readme(readme, path)
 
    console.print("[bold cyan]All done![/bold cyan] Your README.md is ready. \n")


if __name__ == "__main__":
    app()