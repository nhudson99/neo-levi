# ✅ Neo Leviathan WSL Setup - Complete

**Status:** Successfully installed and configured for WSL

## Installation Summary

NL (Neo Leviathan) v0.1.0 has been successfully installed and configured for Windows Subsystem for Linux (WSL).

### What Was Done

✅ **Python Environment**
- Python 3.12.3 verified
- Virtual environment created at `.venv/`
- pip, setuptools, and wheel upgraded

✅ **Package Installation**
- Neo Leviathan installed in editable mode (`pip install -e .`)
- All dependencies installed:
  - typer (CLI framework)
  - typer-shell (Interactive shell)
  - rich (Formatted output)
  - pydantic (Configuration management)
  - requests (HTTP client for LLM communication)

✅ **Configuration**
- Config directory created: `~/.neo-leviathan/`
- `.env` file configured with WSL defaults:
  - Ollama URL: `http://localhost:11434`
  - Default Model: `phi3:mini`
  - Timeout: 300 seconds

✅ **Verification**
- ✓ `nl --help` works
- ✓ `nl config-info` displays configuration correctly
- ✓ `nl run` executes shell commands
- ✓ `nl tools` shows available security tools (ready to install)

## Quick Start

### Activate Virtual Environment
```bash
cd /mnt/c/Users/natha/repos/neo-leviathan/neo-levi
source .venv/bin/activate
```

### Available Commands
```bash
neo-levi                  # Launch interactive shell
neo-levi chat             # Chat with LLM (requires Ollama running)
neo-levi run <command>    # Execute shell commands
neo-levi tools            # Check/install security tools
neo-levi config-info      # Display configuration
neo-levi version          # Show version
```

### Example: Interactive Shell
```bash
neo-levi
(NL) > help
(NL) > chat "How do I audit SSH configuration?"
(NL) > run netstat -an
(NL) > tools
```

## Configuration

Edit `~/.neo-leviathan/.env` to customize:
- `NL_OLLAMA_URL` - Ollama server endpoint
- `NL_DEFAULT_MODEL` - Default LLM model
- `NL_OLLAMA_TIMEOUT` - Request timeout in seconds
- `NL_DEBUG` - Enable debug logging (true/false)

## Next Steps

### 1. Install Ollama (Optional - for AI chat)
If you want AI-powered chat features, install Ollama:
- Download from https://ollama.ai
- Pull a model: `ollama pull phi3:mini`
- Update `NL_OLLAMA_URL` if Ollama is on a different machine

### 2. Install Security Tools (Optional)
```bash
nl tools          # See what's missing
nl tools --install  # Install recommended tools
```

### 3. Add to PATH (Optional)
To use `neo-levi` from anywhere without activating `.venv`:
```bash
alias neo-levi='/mnt/c/Users/natha/repos/neo-leviathan/neo-levi/.venv/bin/neo-levi'
echo "alias neo-levi='/mnt/c/Users/natha/repos/neo-leviathan/neo-levi/.venv/bin/neo-levi'" >> ~/.bashrc
source ~/.bashrc
```

## Troubleshooting

### "neo-levi command not found"
- Activate the virtual environment: `source .venv/bin/activate`
- Or use the full path: `/mnt/c/Users/natha/repos/neo-leviathan/neo-levi/.venv/bin/neo-levi`

### "Cannot connect to Ollama"
- Make sure Ollama is running: `ollama serve`
- Verify URL in `~/.neo-leviathan/.env` matches your setup
- For WSL to Windows host: Use `http://host.docker.internal:11434` or your Windows IP

### "Permission denied" on tools command
- Some tools require `sudo apt-get` privileges
- Run: `nl tools --install` and provide sudo password when prompted

## Architecture

```
neo-levi/
├── nl/                      # Main package
│   ├── cli.py              # Entry point & shell interface
│   ├── commands.py         # Command implementations
│   ├── config.py           # Configuration management
│   └── __init__.py         # Package initialization
├── .venv/                  # Virtual environment (auto-created)
├── pyproject.toml          # Project metadata & dependencies
└── README.md               # Full documentation
```

## System Information
- **OS:** Linux (WSL2)
- **Python:** 3.12.3
- **Package Version:** 0.1.0
- **Virtual Environment:** `.venv/`

---

**Status:** ✅ Ready to use! Start with: `source .venv/bin/activate && neo-levi`
