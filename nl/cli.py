"""
Main CLI application for Neo Leviathan.

Provides the interactive shell interface and command routing.
"""

import sys
from typing import Optional

import typer
from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from typer_shell import make_typer_shell

from nl.commands import register_commands
from nl.config import config

# Initialize Rich console for beautiful output (with UTF-8 support for cross-platform)
console = Console(force_terminal=True, legacy_windows=False)

# Shared commands app (no callback) so we can mount it in both CLI and shell without warnings
commands_app = typer.Typer(
    add_completion=False,
    rich_markup_mode="rich",
)


@commands_app.command()
def version() -> None:
    """Display version information."""
    from nl import __version__

    console.print(f"[bold cyan]Neo Leviathan[/bold cyan] version [bold green]{__version__}[/bold green]")


@commands_app.command(name="config-info")
def config_info() -> None:
    """Display current configuration."""
    info_text = f"""
# Configuration

- **Ollama URL:** {config.ollama_url}
- **Default Model:** {config.default_model}
- **Config Directory:** {config.config_dir}
- **Debug Mode:** {'Enabled' if config.debug else 'Disabled'}
"""

    console.print(Panel(Markdown(info_text), title="Neo Leviathan Config", border_style="blue"))


# Register security/cyber commands on the shared commands app
register_commands(commands_app)


# Main Typer app with callback to launch the shell by default
app = typer.Typer(
    name="nl",
    help="Neo Leviathan - Interactive Cybersecurity CLI Agent",
    add_completion=False,
    rich_markup_mode="rich",
)

# Expose commands at root of main CLI
app.add_typer(commands_app, name="")


def print_welcome_banner() -> None:
    """Display a welcome banner when the shell starts."""
    welcome_text = """
# Neo Leviathan

Welcome to the Neo Leviathan interactive cybersecurity shell!

## Quick Start
- Type help to see available commands
- Type exit, quit, or press Ctrl+D to exit
- Ask questions directly (forwarded to local LLM)

Version 0.1.0 | Ready for action
"""
    
    panel = Panel(
        Markdown(welcome_text),
        border_style="green",
        padding=(1, 2),
    )
    console.print(panel)
    console.print()


def print_goodbye() -> None:
    """Display a goodbye message when exiting."""
    console.print("\nStay secure! See you next time.\n")


@app.command(name="shell", hidden=True)
def start_shell() -> None:
    """
    Start the interactive Neo Leviathan shell.
    
    This is the default command when running 'nl' without arguments.
    """
    try:
        # Print welcome banner
        print_welcome_banner()
        
        # Create a shell-specific Typer app and mount the shared commands (no callback)
        shell_app = make_typer_shell(
            prompt=config.prompt_style,
            intro="",  # We handle intro ourselves with the banner
            obj=None,
        )

        shell_app.add_typer(commands_app, name="")

        # Start the interactive loop (typer-shell handles cmdloop internally)
        # Pass args=[] so the original "shell" CLI arg is not re-parsed inside the shell app.
        shell_app(args=[])

        # Print goodbye message when the shell exits
        print_goodbye()
        
    except KeyboardInterrupt:
        # Handle Ctrl+C gracefully
        print_goodbye()
        sys.exit(0)
    except Exception as e:
        console.print(f"[bold red]Error starting shell:[/bold red] {e}")
        if config.debug:
            console.print_exception()
        sys.exit(1)


@app.callback(invoke_without_command=True)
def main_callback(
    ctx: typer.Context,
    version_flag: Optional[bool] = typer.Option(
        None,
        "--version",
        "-v",
        help="Show version and exit",
        is_flag=True,
    ),
) -> None:
    """
    Neo Leviathan - Interactive Cybersecurity CLI Agent.

    Run without arguments to start the interactive shell.
    """
    if version_flag:
        version()
        raise typer.Exit()

    # If no subcommand is provided, start the shell
    if ctx.invoked_subcommand is None:
        start_shell()


# Entry point for the CLI
def main() -> None:
    """Entry point for the installed CLI command."""
    try:
        app()
    except KeyboardInterrupt:
        print_goodbye()
        sys.exit(0)
    except Exception as e:
        console.print(f"[bold red]Unexpected error:[/bold red] {e}")
        if config.debug:
            console.print_exception()
        sys.exit(1)


if __name__ == "__main__":
    main()
