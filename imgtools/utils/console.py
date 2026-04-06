from rich.console import Console

console = Console()


def success(msg: str) -> None:
    console.print(f"[bold green]✓[/] {msg}")


def error(msg: str) -> None:
    console.print(f"[bold red]✗[/] {msg}")


def info(msg: str) -> None:
    console.print(f"[bold blue]ℹ[/] {msg}")


def verbose(msg: str, is_verbose: bool) -> None:
    if is_verbose:
        console.print(f"[dim]{msg}[/]")
