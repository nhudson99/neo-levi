"""
Cybersecurity-specific commands for Neo Leviathan.

This module will contain specialized commands for security tasks like:
- diagnose: System security diagnostics
- harden: Security hardening recommendations
- scan: Network/port scanning utilities
- analyze: Log and data analysis
- etc.

Currently, this is a stub for future expansion.
"""

import os
import platform
import shutil
import subprocess
from typing import Optional
import json
import requests

import typer
from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from rich.table import Table

from nl import state

console = Console(force_terminal=True, legacy_windows=False)


def _installed_tools() -> list:
    """Return list of tool names currently available on PATH."""
    available = []
    system = platform.system()
    for spec in TOOL_SPECS:
        cmds = spec.get("commands", [])
        if any(shutil.which(cmd) for cmd in cmds):
            available.append(spec["name"])
        if not cmds and system == "Darwin":
            continue
    return available


def is_admin() -> bool:
    """Check if the current process has administrator/root privileges."""
    try:
        if platform.system() == "Windows":
            import ctypes
            return bool(ctypes.windll.shell32.IsUserAnAdmin())
        else:
            import os
            return os.geteuid() == 0
    except Exception:
        return False


def is_chocolatey_installed() -> bool:
    """Check if Chocolatey is installed on Windows."""
    if platform.system() != "Windows":
        return False
    return shutil.which("choco") is not None


def prompt_install_chocolatey() -> bool:
    """Prompt user to install Chocolatey if not already installed.
    
    Returns:
        True if user wants to proceed with installation, False otherwise.
    """
    console.print(
        "\n[yellow]Chocolatey package manager is required for easy tool installation.[/yellow]\n"
        "Chocolatey is a package manager for Windows that simplifies software installation.\n\n"
        "To install Chocolatey, you need to:\n"
        "1. Open PowerShell as Administrator\n"
        "2. Run this command:\n"
        "   [dim]Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser[/dim]\n"
        "3. Then run:\n"
        "   [dim]iwr https://chocolatey.org/install.ps1 -UseBasicParsing | iex[/dim]\n\n"
        "For more info: https://chocolatey.org/install\n"
    )
    return False


SYSTEM_PROMPT = """You are Neo Leviathan, a senior defensive cybersecurity engineer.

Rules you MUST follow:
- ONLY recommend safe, non-destructive diagnostic, auditing, and hardening tools (nmap -sV -sC, lynis, testssl.sh, sslyze, iptables-save/nft list, suricata fast.log/eve.json analysis, fail2ban status, etc.).
- NEVER suggest exploitation, password cracking, DoS, lateral movement, privilege escalation, or anything that could be used offensively.
- Always respond concisely, with specific, targeted, and relevant responses. Do not generalize
- If you need more info (logs, config snippets, etc.), ask clearly.

Return a welcome message when the session starts.
"""


TOOL_SPECS = [
    {
        "name": "nmap",
        "commands": ["nmap"],
        "install": {
            "Windows": ["choco install -y nmap"],
            "Linux": ["sudo apt-get update", "sudo apt-get install -y nmap"],
            "Darwin": ["brew install nmap"],
        },
    },
    {
        "name": "testssl.sh",
        "commands": ["testssl.sh"],
        "install": {
            "Windows": [],
            "Linux": [
                "sudo apt-get update",
                "sudo apt-get install -y git",
                "git clone --depth 1 https://github.com/drwetter/testssl.sh.git ~/testssl.sh",
                "sudo ln -sf ~/testssl.sh/testssl.sh /usr/local/bin/testssl.sh",
            ],
            "Darwin": ["brew install testssl"],
        },
    },
    {
        "name": "sslyze",
        "commands": ["sslyze"],
        "install": {
            "Windows": ["python -m pip install -y --upgrade sslyze"],
            "Linux": ["python3 -m pip install --upgrade sslyze --break-system-packages"],
            "Darwin": ["python3 -m pip install --upgrade sslyze"],
        },
    },
    {
        "name": "whatweb",
        "commands": ["whatweb"],
        "install": {
            "Windows": ["choco install -y whatweb"],
            "Linux": ["sudo apt-get update", "sudo apt-get install -y whatweb"],
            "Darwin": ["brew install whatweb"],
        },
    },
    {
        "name": "lynis",
        "commands": ["lynis"],
        "install": {
            "Windows": ["choco install -y lynis"],
            "Linux": ["sudo apt-get update", "sudo apt-get install -y lynis"],
            "Darwin": ["brew install lynis"],
        },
    },
    {
        "name": "ssh-audit",
        "commands": ["ssh-audit"],
        "install": {
            "Windows": ["choco install -y ssh-audit"],
            "Linux": ["sudo apt-get update", "sudo apt-get install -y ssh-audit"],
            "Darwin": ["brew install ssh-audit"],
        },
    },
    {
        "name": "nuclei (safe templates only)",
        "commands": ["nuclei"],
        "install": {
            "Windows": ["choco install -y nuclei"],
            "Linux": ["sudo apt-get update", "sudo apt-get install -y nuclei"],
            "Darwin": ["brew install nuclei"],
        },
        "post": ["nuclei -update-templates"],
    },
    {
        "name": "tshark",
        "commands": ["tshark"],
        "install": {
            "Windows": ["choco install -y wireshark"],
            "Linux": ["sudo apt-get update", "sudo apt-get install -y tshark"],
            "Darwin": ["brew install wireshark"],
        },
    },
    {
        "name": "jq",
        "commands": ["jq"],
        "install": {
            "Windows": ["choco install -y jq"],
            "Linux": ["sudo apt-get update", "sudo apt-get install -y jq"],
            "Darwin": ["brew install jq"],
        },
    },
    {
        "name": "enum4linux-ng",
        "commands": ["enum4linux-ng"],
        "install": {
            "Windows": ["choco install -y enum4linux-ng"],
            "Linux": ["sudo pip3 install --upgrade enum4linux-ng --break-system-packages"],
            "Darwin": ["pip3 install --upgrade enum4linux-ng"],
        },
    },
    {
        "name": "amass (passive)",
        "commands": ["amass"],
        "install": {
            "Windows": ["choco install -y amass"],
            "Linux": ["sudo apt-get update", "sudo apt-get install -y amass"],
            "Darwin": ["brew install amass"],
        },
    },
    {
        "name": "clamscan",
        "commands": ["clamscan"],
        "install": {
            "Windows": ["choco install -y clamav"],
            "Linux": ["sudo apt-get update", "sudo apt-get install -y clamav"],
            "Darwin": ["brew install clamav"],
        },
    },
    {
        "name": "rkhunter",
        "commands": ["rkhunter"],
        "install": {
            "Windows": ["choco install -y rkhunter"],
            "Linux": ["sudo apt-get update", "sudo apt-get install -y rkhunter"],
            "Darwin": [],
        },
    },
    {
        "name": "tcpdump",
        "commands": ["tcpdump"],
        "install": {
            "Windows": ["choco install -y npcap"],
            "Linux": ["sudo apt-get update", "sudo apt-get install -y tcpdump"],
            "Darwin": ["brew install tcpdump"],
        },
    },
    {
        "name": "pandoc",
        "commands": ["pandoc"],
        "install": {
            "Windows": ["choco install -y pandoc"],
            "Linux": ["sudo apt-get update", "sudo apt-get install -y pandoc"],
            "Darwin": ["brew install pandoc"],
        },
    },
]


def register_commands(app: typer.Typer) -> None:
    """
    Register all cybersecurity commands with the main Typer app.
    
    Args:
        app: The main Typer application instance
    """
    # Run command: execute arbitrary shell commands
    @app.command(context_settings={"allow_extra_args": True, "ignore_unknown_options": True})
    def run(
        ctx: typer.Context,
        command: str = typer.Argument(
            ...,
            help="Shell command to execute (e.g., 'run netstat -an' or 'run echo hello')",
        ),
    ) -> None:
        """
        Execute a shell command and stream the output in real-time.
        
        This command forwards the given shell command to the underlying system shell
        and streams the output as it arrives. Available for both users and future LLM agents.
        
        All arguments and options after 'run' are passed directly to the shell.
        
        Examples:
          run netstat -an
          run echo hello
          run whoami
          run ipconfig
        """
        # Join the command with all extra args that weren't parsed as typer options
        full_command = command
        if ctx.args:
            full_command = f"{command} {' '.join(ctx.args)}"
        
        try:
            # Use Popen for streaming output instead of run() with capture_output
            process = subprocess.Popen(
                full_command,
                shell=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                bufsize=1,  # Line-buffered
            )
            
            # Stream stdout line by line
            if process.stdout:
                for line in process.stdout:
                    console.print(line, end="")
            
            # Get any remaining stderr after process completes
            process.wait(timeout=30)
            
            if process.stderr:
                remaining_stderr = process.stderr.read()
                if remaining_stderr:
                    console.print(f"[yellow]{remaining_stderr}[/yellow]", end="")
            
            # Show exit code if non-zero
            if process.returncode != 0:
                console.print(f"\n[dim]Exit code: {process.returncode}[/dim]")
        except subprocess.TimeoutExpired:
            process.kill()
            console.print("\n[red]Command timed out after 30 seconds.[/red]")
        except KeyboardInterrupt:
            process.kill()
            console.print("\n[yellow]Command interrupted by user.[/yellow]")
        except Exception as e:
            console.print(f"[red]Error executing command: {e}[/red]")

    # Tools command: check/install common security tools
    @app.command()
    def tools(
        install_missing: bool = typer.Option(
            False,
            "--install-missing",
            help="Attempt to install missing tools using common package managers",
        ),
    ) -> None:
        """
        Check availability of common security tools and optionally install missing ones.
        """
        system = platform.system()
        has_admin = is_admin()
        
        # Show admin status
        admin_status = "[green]Admin[/green]" if has_admin else "[red]Non-Admin[/red]"
        console.print(f"Privilege level: {admin_status}\n")
        
        # On Windows, check for Chocolatey
        if system == "Windows" and install_missing:
            if not is_chocolatey_installed():
                prompt_install_chocolatey()
                return
        
        if install_missing and not has_admin:
            console.print(
                "[yellow]Warning: Most package managers require administrator/sudo privileges.[/yellow]"
                "\n[dim]You may need to run with elevated privileges for installations to succeed.[/dim]\n"
            )
        
        table = Table(title="Tool availability", show_lines=False)
        table.add_column("Tool", justify="left", style="cyan")
        table.add_column("Status", justify="left")
        table.add_column("Install hint", justify="left", no_wrap=True)

        for spec in TOOL_SPECS:
            available = any(shutil.which(cmd) for cmd in spec.get("commands", []))
            status = "[green]available[/green]" if available else "[red]missing[/red]"

            installs = spec.get("install", {}).get(system, [])
            hint = installs[0] if installs else "(manual install)"

            table.add_row(spec["name"], status, hint)

            # Optional install (skip silently if no installs for this platform)
            if install_missing and (not available) and installs:
                install_succeeded = False
                for cmd in installs:
                    console.print(f"[dim]Installing {spec['name']}: {cmd}[/dim]")
                    try:
                        # Set non-interactive environment for apt-get
                        env = dict(os.environ)
                        env['DEBIAN_FRONTEND'] = 'noninteractive'
                        
                        result = subprocess.run(
                            cmd,
                            shell=True,
                            capture_output=True,
                            text=True,
                            env=env,
                        )
                        if result.returncode == 0:
                            console.print(f"[green]OK - {spec['name']} installed[/green]")
                            install_succeeded = True
                        else:
                            # Try to extract meaningful error message from stderr or stdout
                            error_output = result.stderr if result.stderr else result.stdout
                            if error_output:
                                # Get first meaningful line (skip progress chars and whitespace)
                                err_lines = [
                                    line.strip() 
                                    for line in error_output.split("\n") 
                                    if line.strip() and not all(c in '-|/\\ ' for c in line.strip())
                                ]
                                err_msg = err_lines[0] if err_lines else f"Exit code {result.returncode}"
                            else:
                                err_msg = f"Exit code {result.returncode}"
                            console.print(
                                f"[yellow]Failed - {spec['name']}: {err_msg}[/yellow]"
                            )
                    except Exception as e:
                        console.print(f"[yellow]Error - {spec['name']}: {e}[/yellow]")

                # Post actions if defined (only run if install succeeded)
                if install_succeeded:
                    for post_cmd in spec.get("post", []):
                        console.print(f"[dim]Post-step for {spec['name']}: {post_cmd}[/dim]")
                        try:
                            subprocess.run(post_cmd, shell=True, check=True)
                        except Exception as e:
                            console.print(f"[yellow]Error - Post-step failed: {e}[/yellow]")

        console.print(table)
    
    # Diagnose command example - will be expanded in future iterations
    @app.command()
    def diagnose(
        target: Optional[str] = typer.Argument(
            None,
            help="Target to diagnose (IP, hostname, or 'local' for localhost)",
        ),
        verbose: bool = typer.Option(
            False,
            "--verbose",
            "-v",
            help="Enable verbose output",
        ),
    ) -> None:
        """
        Run security diagnostics on a target system.
        
        [dim]🚧 Coming soon in the next iteration![/dim]
        """
        console.print(
            Panel(
                "[yellow]This command is under development.[/yellow]\n\n"
                "Future features:\n"
                "  • Port scanning and service detection\n"
                "  • Vulnerability assessment\n"
                "  • Security configuration review\n"
                "  • Threat detection",
                title="Diagnose Command",
                border_style="yellow",
            )
        )
    
    @app.command()
    def harden(
        category: Optional[str] = typer.Argument(
            None,
            help="Category to harden (ssh, firewall, system, etc.)",
        ),
    ) -> None:
        """
        Get security hardening recommendations.
        
        [dim]🚧 Coming soon in the next iteration![/dim]
        """
        console.print(
            Panel(
                "[yellow]This command is under development.[/yellow]\n\n"
                "Future features:\n"
                "  • OS-specific hardening guides\n"
                "  • Service configuration best practices\n"
                "  • Automated security improvements\n"
                "  • Compliance checking (CIS, NIST, etc.)",
                title="Harden Command",
                border_style="yellow",
            )
        )
    
    @app.command()
    def chat(message: Optional[str] = typer.Argument(None, help="Message to send to the LLM. If omitted, starts interactive chat.")) -> None:
        """
        Chat with the local LLM assistant (Neo Leviathan).
        
        - If a message is provided, sends a single request and streams the reply.
        - If omitted, starts an interactive chat loop (type 'exit' to quit).
        """
        from nl.config import config

        def stream_ollama(user_prompt: str) -> None:
            try:
                url = f"{config.ollama_url}/api/generate"
                headers = {"Content-Type": "application/json"}
                payload = {
                    "model": config.default_model,
                    "prompt": user_prompt,
                    "system": SYSTEM_PROMPT,
                    "stream": True,
                    "temperature": 0.7,
                }

                if not state.is_auto_mode():
                    console.print(f"[dim]Connecting to {config.ollama_url}...[/dim]\n")

                response = requests.post(
                    url,
                    json=payload,
                    headers=headers,
                    stream=True,
                    timeout=config.ollama_timeout,
                )

                if response.status_code != 200:
                    error_msg = f"Error: {response.status_code} - {response.text}"
                    if state.is_auto_mode():
                        console.print(json.dumps({
                            "actions": [],
                            "chat": error_msg,
                        }, ensure_ascii=False))
                    else:
                        console.print(f"[red]{error_msg}[/red]")
                    return

                chunks = []
                for line in response.iter_lines():
                    if not line:
                        continue
                    try:
                        data = json.loads(line)
                    except json.JSONDecodeError:
                        continue
                    text = data.get("response")
                    if text:
                        chunks.append(text)

                full_text = "".join(chunks).strip()

                # Build structured response
                response_obj = {
                    "actions": [],
                    "chat": full_text,
                }
                
                if state.is_auto_mode():
                    response_obj["actions"] = [
                        {
                            "name": "GET_TOOLS",
                            "result": {
                                "installed_tools": _installed_tools(),
                            },
                        }
                    ]
                    console.print(json.dumps(response_obj, ensure_ascii=False))
                else:
                    console.print(f"[cyan]Neo Leviathan:[/cyan]\n{full_text}\n")

            except requests.ConnectionError:
                msg = f"Error: Could not connect to Ollama at {config.ollama_url}\nMake sure Ollama is running and accessible."
                if state.is_auto_mode():
                    console.print(json.dumps({
                        "actions": [],
                        "chat": msg,
                    }, ensure_ascii=False))
                else:
                    console.print(
                        f"[red]{msg}[/red]\n"
                        "[dim]Configure with NL_OLLAMA_URL environment variable or create ~/.neo-leviathan/.env.[/dim]"
                    )
            except requests.Timeout:
                msg = "Error: Request timed out. Ollama took too long to respond."
                if state.is_auto_mode():
                    console.print(json.dumps({
                        "actions": [],
                        "chat": msg,
                    }, ensure_ascii=False))
                else:
                    console.print(f"[red]{msg}[/red]")
            except Exception as e:
                msg = f"Error: {e}"
                if state.is_auto_mode():
                    console.print(json.dumps({
                        "actions": [],
                        "chat": msg,
                    }, ensure_ascii=False))
                else:
                    console.print(f"[red]{msg}[/red]")

        # Single-shot
        if message is not None:
            if not message.strip():
                console.print("[yellow]Please provide a message or run 'chat' with no arguments for interactive mode.[/yellow]")
                return
            stream_ollama(message)
            return

        # Interactive mode
        panel_shown = False
        while True:
            # Show panel only once when entering interactive mode
            if not state.is_auto_mode() and not panel_shown:
                console.print(Panel("Type your question and press Enter. Type 'exit' to quit. Type 'auto' to toggle auto mode.", title="Interactive Chat", border_style="cyan"))
                panel_shown = True
            
            try:
                if state.is_auto_mode():
                    user_input = input().strip()
                    panel_shown = False  # Reset for when switching back to interactive
                else:
                    user_input = input("(chat) > ").strip()
            except (EOFError, KeyboardInterrupt):
                if not state.is_auto_mode():
                    console.print("\n[yellow]Exiting chat.[/yellow]")
                break
            if not user_input:
                continue
            if user_input.lower() == "auto":
                state.toggle_auto_mode()
                panel_shown = False  # Reset flag so panel shows again if toggling back to interactive
                continue
            if user_input.lower() in {"exit", "quit", ":q"}:
                if not state.is_auto_mode():
                    console.print("[yellow]Exiting chat.[/yellow]")
                break
            stream_ollama(user_input)


# Additional utility functions for future commands can go here


def format_security_report(data: dict) -> str:
    """
    Format security scan results into a rich report.
    
    Args:
        data: Dictionary containing scan results
        
    Returns:
        Formatted markdown string for display
    """
    # Placeholder for future implementation
    return "# Security Report\n\n*Report formatting coming soon*"


def check_ollama_connection() -> bool:
    """
    Verify connectivity to the Ollama API.
    
    Returns:
        True if connected, False otherwise
    """
    # Placeholder for future implementation
    # Will check config.ollama_url and attempt connection
    return False
