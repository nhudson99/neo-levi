# Quick Start Guide - Neo Leviathan

## Installation

From the project directory:

```powershell
# Install dependencies in virtual environment
pip install -e .

# Or using the venv directly
.\.venv\Scripts\pip.exe install -e .
```

## Running Neo Leviathan

### Start the Interactive Shell

```powershell
# If installed globally with pipx
nl

# Or using the venv directly
.\.venv\Scripts\nl.exe
```

You'll see a welcome banner and be dropped into an interactive shell with the prompt: `([bold green]NL[/]) >`

### Available Commands (All Modes)

```powershell
# Show version
nl --version
nl version

# Show help
nl --help

# Show configuration
nl config-info

# Security commands (stubs for now)
nl diagnose [target]
nl harden [category]
nl chat "your question"
```

## Interactive Shell Usage

Once in the shell (after running `nl`):

```
([bold green]NL[/]) > help          # Show available commands
([bold green]NL[/]) > version       # Show version
([bold green]NL[/]) > config-info   # Show configuration
([bold green]NL[/]) > diagnose      # Run diagnostics (stub)
([bold green]NL[/]) > harden        # Get hardening tips (stub)
([bold green]NL[/]) > chat "message" # Chat with LLM (stub)
([bold green]NL[/]) > exit          # Exit the shell
```

### Exiting the Shell

- Type `exit` or `quit`
- Press `Ctrl+D`
- Press `Ctrl+C`

## Configuration

Create a `.env` file in your project root or set environment variables:

```bash
NL_OLLAMA_URL=http://localhost:11434
NL_DEFAULT_MODEL=llama3.2
NL_DEBUG=false
```

## Testing

Run the test script to verify everything works:

```powershell
python test_installation.py
```

## What Works in v0.1.0 (MVP)

✅ Interactive shell with custom prompt  
✅ Beautiful Rich-based UI with panels and markdown  
✅ Configuration management via environment variables  
✅ Command-line mode (run commands without entering shell)  
✅ Interactive mode (persistent shell session)  
✅ Help system  
✅ Version command  
✅ Configuration display  
✅ Stub commands (diagnose, harden, chat)  
✅ Cross-platform support (Windows/Linux/macOS)  
✅ Graceful exit handling (Ctrl+C, Ctrl+D)  

## Coming in v0.2.0

🔄 Ollama LLM integration for real chat  
🔄 Default catch-all command (forward free text to LLM)  
🔄 Actual implementation of `diagnose` (port scanning)  
🔄 Actual implementation of `harden` (security recommendations)  
🔄 Command history in shell  
🔄 Auto-completion  

## Project Structure

```
neo-levi/
├── nl/
│   ├── __init__.py       # Package initialization
│   ├── cli.py            # Main CLI + shell logic
│   ├── commands.py       # Cybersecurity commands
│   └── config.py         # Configuration management
├── pyproject.toml        # Project metadata
├── README.md             # Full documentation
├── QUICKSTART.md         # This file
└── test_installation.py  # Test suite
```

## Troubleshooting

### Command not found: nl

Make sure you installed the package:
```powershell
pip install -e .
```

If using pipx:
```powershell
pipx install .
```

### Import errors

Reinstall dependencies:
```powershell
pip install typer typer-shell rich pydantic pydantic-settings
```

### Shell doesn't start

Check if `typer-shell` is installed:
```powershell
pip list | Select-String typer-shell
```

## Need Help?

- Check the full README.md
- Run `nl --help`
- Open an issue on GitHub

---

**Happy hacking! Stay secure!** 🛡️
