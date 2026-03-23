from pathlib import Path
from rich.console import Console

console = Console()

Ignore_Dirs = {
    ".git", ".idea", ".vscode",
    "node_modules", "__pycache__",
    ".venv", "venv", "env",
    "dist", "build", ".mypy_cache",
    ".pytest_cache", "coverage", ".tox"
}


Priority_config_files = {
    "pyproject.toml", "setup.py", "setup.cfg",   
    "requirements.txt", "requirements-dev.txt",   
    "package.json", "package-lock.json",           
    "cargo.toml",                                  
    "go.mod",                                      
    "pom.xml",                                     
    "dockerfile", "docker-compose.yml",            
    ".env.example",                                
    "makefile",                                    
}


Entry_point_names = {
    "main.py", "app.py", "cli.py", "run.py",      
    "index.js", "app.js", "server.js",             
    "index.ts", "app.ts",                          
    "main.go",                                     
    "main.rs",                                     
    "main.java",                                  
}


Allowed_extensions = {
    ".py", ".js", ".ts", ".jsx", ".tsx",
    ".java", ".c", ".cpp", ".go", ".rs",
    ".md", ".txt", ".json", ".yaml", ".yml",
    ".toml", ".sh"
}

max_file_size_kb = 100
token_budget = 80_000
chars_per_token = 4

def estimate_tokens(text: str) -> int:
    return len(text) // chars_per_token


def is_ignored(file: Path) -> bool:
    return any(part in Ignore_Dirs for part in file.parts)

def scan_directory(path: Path) -> dict[str, str]:
    tier1, tier2, tier3 = {}, {}, {}


    for file in path.rglob("*"):

        if is_ignored(file):
            continue

        if not file.is_file():
            continue

        if file.stat().st_size > max_file_size_kb * 1024:
            console.print(f"[yellow] Skipping large file:[/yellow] {file.relative_to(path)}")
            continue

        relative = str(file.relative_to(path))
        filename_lower = file.name.lower()

        if filename_lower in Priority_config_files:
            tier1[relative] = file
        elif filename_lower in Entry_point_names:
            tier2[relative] = file
        elif file.suffix in Allowed_extensions:
            tier3[relative] = file


    collected = {}
    total_tokens = 0

    def collect(files: dict[str, Path], tier_name: str):
        nonlocal total_tokens

        for relative, file in files.items():
            if total_tokens >= token_budget:
                console.print(f"[yellow] Token budget reached. Stopping at {total_tokens:,} tokens.[/yellow]")
                break

            try:
                content = file.read_text(encoding="utf-8", errors="ignore")
                tokens = estimate_tokens(content)

                if total_tokens + tokens > token_budget:
                    console.print(f"[yellow] Skipping (would exceed budget):[/yellow] {relative}")
                    continue

                collected[relative] = content
                total_tokens += tokens
                console.print(f" [dim][{tier_name}] → {relative} (~{tokens:,} tokens)[/dim]")

            except Exception as e:
                console.print(f"[yellow]⚠ Could not read:[/yellow] {file.name} — {e}")

    console.print("\n[bold cyan]── Tier 1: Config Files ──[/bold cyan]")
    collect(tier1, "config")

    console.print("\n[bold cyan]── Tier 2: Entry Points ──[/bold cyan]")
    collect(tier2, "entry")

    console.print("\n[bold cyan]── Tier 3: Remaining Files ──[/bold cyan]")
    collect(tier3, "other")


    console.print(f"\n[bold green]✔ Collected {len(collected)} files "
                  f"(~{total_tokens:,} / {token_budget:,} tokens used)[/bold green]\n")

    return collected