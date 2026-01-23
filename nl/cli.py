"""
Main CLI application for Neo Leviathan.

Provides the interactive shell interface and command routing.
"""

import json
import sys
from typing import Optional

import requests
import typer
from click_shell._compat import readline
from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from typer_shell import make_typer_shell

from nl.commands import register_commands, _installed_tools, SYSTEM_PROMPT
from nl.config import config
from nl import state
from nl.action_parser import parse_actions_from_response, extract_clean_text
from nl.tasks import create_task, get_task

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


@commands_app.command(name="auto")
def toggle_auto_mode() -> None:
    """Toggle agent auto-mode (also bound to Alt+A inside the shell)."""
    enabled = state.toggle_auto_mode()
    status = "ON" if enabled else "OFF"
    console.print(f"[bold green]Auto mode {status}[/bold green]")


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
- Type your question directly to chat with the LLM
- Prefix commands with / to run them (e.g., /tools, /run whoami)
- Type 'exit', 'quit', or press Ctrl+D to exit
- Type 'auto' to toggle auto mode (visible as (auto) in prompt)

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

def _bind_alt_a_macro() -> None:
    """Bind Alt+A to inject the `auto` command inside the shell."""
    if readline:
        try:
            # Meta-a (Alt+A) will send the `auto` command and newline
            readline.parse_and_bind(r'"\ea": "auto\n"')
        except Exception:
            # Non-fatal if binding fails; shell still works
            pass


def _prompt_text() -> str:
    """Return dynamic prompt reflecting auto-mode state."""
    prefix = "\033[32m(auto)\033[0m " if state.is_auto_mode() else ""
    return f"{prefix}{config.prompt_style}"


def _chat_or_command_handler(line: str) -> None:
    """Handle input: chat by default, or run command if prefixed with /."""
    import typer
    
    if not line.strip():
        return
    
    # Toggle auto mode by typing 'auto' (no slash)
    if line.strip().lower() == "auto":
        state.toggle_auto_mode()
        return

    # Command mode: prefixed with '/'
    if line.startswith("/"):
        cmd_line = line[1:].strip()
        if not cmd_line:
            console.print("[yellow]Please provide a command after /[/yellow]")
            return
        
        # Parse the command and invoke it through the commands_app
        try:
            # Split the command line into parts for typer to parse
            import shlex
            cmd_parts = shlex.split(cmd_line)
            
            # Invoke the command through the commands_app
            commands_app(cmd_parts, standalone_mode=False)
        except SystemExit:
            # Typer raises SystemExit on completion, which is normal
            pass
        except Exception as e:
            console.print(f"[red]Error running command: {e}[/red]")
        return
    
    # Chat mode: default
    try:
        url = f"{config.ollama_url}/api/generate"
        headers = {"Content-Type": "application/json"}
        
        # Build the user prompt
        user_prompt = line
        
        # In auto mode with no active task, inject task creation instruction
        system_prompt = SYSTEM_PROMPT
        if state.is_auto_mode() and not state.get_active_task_id():
            task_instruction = """
If the user request is actionable, you MUST:
1. Emit a CREATE_TASK action with a clear title and description
2. Emit a TODO_LIST action with specific, measurable subtasks
3. You MAY emit EXECUTE_COMMAND to run a shell command when needed
4. You MAY emit UPDATE_TODO to advance checklist progress
5. When all steps are done, emit COMPLETE_TASK to mark the task finished and allow new tasks
6. When proposing EXECUTE_COMMAND that might take long (scans, installs, large outputs), emphasize speed and accuracy: choose fast/safe flags, narrow scope, and avoid redundant work.
7. Formats:
    - <action type=\"CREATE_TASK\" title=\"...\" description=\"...\"></action>
    - <action type=\"TODO_LIST\" task_id=\"task_N\" items='[{\"title\": \"...\", \"status\": \"pending\"}, ...]'></action>
    - <action type=\"EXECUTE_COMMAND\" command=\"...\"></action>
    - <action type=\"UPDATE_TODO\" task_id=\"task_N\" todo_id=\"todo_M\" status=\"completed\"></action>
    - <action type=\"COMPLETE_TASK\" task_id=\"task_N\"></action>

If the request is just a question or conversation, respond normally without creating a task."""
            system_prompt = SYSTEM_PROMPT + task_instruction
        
        def _stream_llm(prompt_text: str, sys_prompt: str) -> str:
            """Call LLM with streaming; return full text or empty string on failure."""
            payload = {
                "model": config.default_model,
                "prompt": prompt_text,
                "system": sys_prompt,
                "stream": True,
                "temperature": 0.7,
            }

            # Show a spinner while we wait for the LLM response
            with console.status("[bold green]Thinking...", spinner="dots12"):
                resp = requests.post(
                    url,
                    json=payload,
                    headers=headers,
                    stream=True,
                    timeout=config.ollama_timeout,
                )

            if resp.status_code != 200:
                error_msg = f"Error: {resp.status_code} - {resp.text}"
                if state.is_auto_mode():
                    console.print(json.dumps({"actions": [], "chat": error_msg}, ensure_ascii=False))
                else:
                    console.print(f"[red]{error_msg}[/red]")
                return ""

            chunks_local: list[str] = []
            for resp_line in resp.iter_lines():
                if not resp_line:
                    continue
                try:
                    data_line = json.loads(resp_line)
                except json.JSONDecodeError:
                    continue
                text_piece = data_line.get("response")
                if text_piece:
                    chunks_local.append(text_piece)

            return "".join(chunks_local).strip()

        def _execute_command_streaming(cmd: str) -> dict:
            """Execute a shell command, stream output to console, and capture sample for LLM feedback."""
            import subprocess

            output_lines: list[str] = []
            max_capture_chars = 8000
            captured_len = 0

            try:
                process = subprocess.Popen(
                    cmd,
                    shell=True,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    text=True,
                    bufsize=1,
                )

                # Stream stdout
                if process.stdout:
                    for line in process.stdout:
                        console.print(line, end="")
                        if captured_len < max_capture_chars:
                            output_lines.append(line)
                            captured_len += len(line)

                # After process completes, capture any remaining stderr
                process.wait()
                if process.stderr:
                    remaining_err = process.stderr.read()
                    if remaining_err:
                        console.print(f"[yellow]{remaining_err}[/yellow]", end="")
                        if captured_len < max_capture_chars:
                            output_lines.append(remaining_err)
                            captured_len += len(remaining_err)

                return {
                    "exit_code": process.returncode,
                    "output_sample": "".join(output_lines)[-max_capture_chars:],
                }
            except Exception as e:
                return {"exit_code": -1, "error": str(e), "output_sample": ""}

        def _process_actions(parsed_actions: list, actions_log: list) -> None:
            """Execute parsed actions and append results to actions_log."""
            for action in parsed_actions:
                if action.get("name") == "CREATE_TASK":
                    params = action.get("params", {})
                    # If a task is already active, avoid duplicating
                    existing_id = state.get_active_task_id()
                    if existing_id:
                        actions_log.append({
                            "name": "CREATE_TASK",
                            "params": params,
                            "result": {
                                "ignored": True,
                                "reason": "Task already active",
                                "task_id": existing_id,
                            },
                        })
                    else:
                        task = create_task(
                            params.get("title", "Untitled Task"),
                            params.get("description", "")
                        )
                        state.set_active_task_id(task.id)
                        actions_log.append({
                            "name": "CREATE_TASK",
                            "params": params,
                            "result": {
                                "task_id": task.id,
                                "task_title": task.title,
                                "created_at": task.created_at,
                                "status": task.status,
                                "todo_items": task.to_dict()["todo_items"],
                            },
                        })
                elif action.get("name") == "TODO_LIST":
                    params = action.get("params", {})
                    task_id = params.get("task_id", "")
                    items = params.get("items", [])

                    task = get_task(task_id)
                    if task:
                        task.set_todo_items(items)
                        actions_log.append({
                            "name": "TODO_LIST",
                            "params": params,
                            "result": {
                                "task_id": task.id,
                                "updated": True,
                                "todo_items": task.to_dict()["todo_items"],
                            },
                        })
                    else:
                        actions_log.append({
                            "name": "TODO_LIST",
                            "params": params,
                            "result": {
                                "task_id": task_id,
                                "updated": False,
                                "error": "Task not found",
                            },
                        })
                elif action.get("name") == "EXECUTE_COMMAND":
                    params = action.get("params", {})
                    cmd = params.get("command", "").strip()
                    if not cmd:
                        actions_log.append({
                            "name": "EXECUTE_COMMAND",
                            "params": params,
                            "result": {"error": "Empty command"},
                        })
                    else:
                        console.print(f"[dim]Executing: {cmd}[/dim]")
                        result = _execute_command_streaming(cmd)
                        actions_log.append({
                            "name": "EXECUTE_COMMAND",
                            "params": params,
                            "result": result,
                        })
                elif action.get("name") == "UPDATE_TODO":
                    params = action.get("params", {})
                    task_id = params.get("task_id", "")
                    todo_id = params.get("todo_id", "")
                    status_val = params.get("status", "")
                    task = get_task(task_id)
                    if not task:
                        actions_log.append({
                            "name": "UPDATE_TODO",
                            "params": params,
                            "result": {
                                "updated": False,
                                "error": "Task not found",
                            },
                        })
                    else:
                        ok = task.update_todo_item_status(todo_id, status_val)
                        actions_log.append({
                            "name": "UPDATE_TODO",
                            "params": params,
                            "result": {
                                "updated": ok,
                                "todo_items": task.to_dict()["todo_items"],
                            },
                        })
                elif action.get("name") == "COMPLETE_TASK":
                    params = action.get("params", {})
                    task_id = params.get("task_id", "")
                    task = get_task(task_id)
                    if not task:
                        actions_log.append({
                            "name": "COMPLETE_TASK",
                            "params": params,
                            "result": {
                                "completed": False,
                                "error": "Task not found",
                            },
                        })
                    else:
                        task.status = "completed"
                        # Clear active task if this is the active one
                        if state.get_active_task_id() == task_id:
                            state.clear_active_task()
                        actions_log.append({
                            "name": "COMPLETE_TASK",
                            "params": params,
                            "result": {
                                "completed": True,
                                "task_id": task.id,
                                "final_status": task.status,
                            },
                        })

        # First LLM call with user prompt
        full_text = _stream_llm(user_prompt, system_prompt)
        if not full_text:
            return

        parsed_actions = parse_actions_from_response(full_text)
        display_text = extract_clean_text(full_text)

        actions_data = []
        if state.is_auto_mode():
            actions_data = [
                {
                    "name": "GET_TOOLS",
                    "result": {"installed_tools": _installed_tools()},
                }
            ]

            _process_actions(parsed_actions, actions_data)

            # If we executed actions (aside from GET_TOOLS), loop back to LLM with results
            actionable_results = [a for a in actions_data if a.get("name") != "GET_TOOLS"]
            if actionable_results:
                feedback_prompt = (
                    "Previous user request:\n"
                    f"{user_prompt}\n\n"
                    "Action results just executed by Neo Leviathan:\n"
                    f"{json.dumps(actionable_results, ensure_ascii=False)}\n\n"
                    "Given these results, continue the task. Emit next actions (e.g., TODO_LIST updates, UPDATE_TODO, EXECUTE_COMMAND) if needed."
                )

                follow_text = _stream_llm(feedback_prompt, system_prompt)
                if follow_text:
                    parsed_follow = parse_actions_from_response(follow_text)
                    follow_display = extract_clean_text(follow_text)
                    _process_actions(parsed_follow, actions_data)
                    if follow_display:
                        display_text = follow_display

        if config.debug:
            response_obj = {"actions": actions_data, "chat": display_text}
            console.print(json.dumps(response_obj, ensure_ascii=False))
        else:
            if state.is_auto_mode():
                console.print(display_text)
            else:
                console.print(f"[cyan]Neo Leviathan:[/cyan]\n{display_text}\n")

    except requests.ConnectionError:
        msg = f"Error: Could not connect to Ollama at {config.ollama_url}\nMake sure Ollama is running and accessible."
        if state.is_auto_mode():
            console.print(msg)
        else:
            console.print(f"[red]{msg}[/red]")
    except requests.Timeout:
        msg = "Error: Request timed out. Ollama took too long to respond."
        if state.is_auto_mode():
            console.print(msg)
        else:
            console.print(f"[red]{msg}[/red]")
    except Exception as e:
        msg = f"Error: {e}"
        if state.is_auto_mode():
            console.print(msg)
        else:
            console.print(f"[red]{msg}[/red]")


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
            prompt=_prompt_text,
            intro="",  # We handle intro ourselves with the banner
            obj=None,
            user_callback=lambda ctx: _bind_alt_a_macro(),
        )

        shell_app.add_typer(commands_app, name="")
        
        # Add a default command that intercepts unmatched input for chat/command dispatch
        @shell_app.command(name="default", hidden=True)
        def default_handler(ctx: typer.Context, line: str = typer.Argument(...)) -> None:
            """Default handler for chat and / commands."""
            _chat_or_command_handler(line)
        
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
    debug_flag: Optional[bool] = typer.Option(
        None,
        "--debug",
        "-d",
        help="Enable debug logs and full AI response output",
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

    # Enable debug if requested
    if debug_flag:
        try:
            config.debug = True
            console.print("[dim]Debug mode enabled[/dim]")
        except Exception:
            pass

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
