# 🛡️ Neo Leviathan

**Neo Leviathan** is an interactive cybersecurity CLI agent that provides AI-powered security assistance, diagnostics, and automation tools—all from your terminal.

## ✨ Features

- 🎯 **Interactive Shell**: Beautiful REPL interface powered by Typer and Rich
- 🤖 **AI Assistant**: Integration with local LLM (Ollama) for security guidance
- 🔒 **Security Commands**: Diagnostic, hardening, and analysis tools (coming soon)
- 🎨 **Rich Output**: Colorful, formatted terminal output with panels and markdown
- ⚙️ **Configurable**: Environment-based configuration with sensible defaults
- 🚀 **Fast & Modern**: Built with Python 3.10+ and modern CLI best practices

## 📦 Installation

### Using pipx (recommended)

```bash
pipx install .
```

### Using pip

```bash
pip install .
```

### Development Installation

```bash
# Clone the repository
git clone https://github.com/nhudson99/neo-levi.git
cd neo-levi

# Install in editable mode with dev dependencies
pip install -e ".[dev]"
```

## 🚀 Quick Start

### Start the Interactive Shell

Simply run:

```bash
neo-levi
```

This opens the Neo Leviathan interactive shell with a custom prompt and rich interface.

### Available Commands

Run inside the shell or directly from the command line:

```bash
# Show version
nl version

# Show configuration
nl config-info

# Future commands (stubs for now):
nl diagnose        # Security diagnostics
nl harden          # Hardening recommendations
nl chat "message"  # LLM chat (coming soon)
```

### Exiting the Shell

- Type `exit` or `quit`
- Press `Ctrl+D`
- Press `Ctrl+C`

## ⚙️ Configuration

Neo Leviathan uses environment variables with the `NL_` prefix or a `.env` file:

```bash
# Ollama Configuration
NL_OLLAMA_URL=http://localhost:11434
NL_DEFAULT_MODEL=llama3.2

# Shell Customization
NL_PROMPT_STYLE="([bold green]NL[/]) > "
NL_HISTORY_ENABLED=true

# Application Settings
NL_DEBUG=false
NL_CONFIG_DIR=~/.neo-leviathan
```

Create a `.env` file in your project directory or set environment variables to customize behavior.

## 🎯 Usage Examples

### Interactive Mode

```bash
$ nl

🛡️  Neo Leviathan
Welcome to the Neo Leviathan interactive cybersecurity shell!

Quick Start
- Type help to see available commands
- Type exit, quit, or press Ctrl+D to exit
- Ask questions directly (forwarded to local LLM)

Version 0.1.0 | Ready for action 🚀

([bold green]NL[/]) > help
([bold green]NL[/]) > version
([bold green]NL[/]) > diagnose
([bold green]NL[/]) > exit

👋 Stay secure! See you next time.
```

### Command-Line Mode

```bash
# Check version
nl --version

# View configuration
nl config-info

# Run specific commands
nl diagnose local --verbose
```

## 🏗️ Project Structure

```
neo-levi/
├── nl/
│   ├── __init__.py       # Package initialization
│   ├── cli.py            # Main CLI app and shell logic
│   ├── commands.py       # Cybersecurity commands (stubs)
│   └── config.py         # Configuration management
├── pyproject.toml        # Project metadata and dependencies
├── README.md             # This file
└── .gitignore           # Git ignore patterns
```

## 🛠️ Development

### Prerequisites

- Python 3.10 or higher
- pip or pipx
- (Optional) Ollama for LLM features

### Running Tests

```bash
pytest
```

### Code Formatting

```bash
# Format with black
black nl/

# Lint with ruff
ruff check nl/
```

## 🗺️ Roadmap

### Current Version (0.1.0 - MVP)
- ✅ Interactive shell with custom prompt
- ✅ Beautiful Rich-based UI
- ✅ Configuration management
- ✅ Command stubs for future features

### Next Iteration (0.2.0)
- 🔄 Ollama LLM integration for chat
- 🔄 Implement `diagnose` command (port scanning, service detection)
- 🔄 Implement `harden` command (security recommendations)
- 🔄 Command history and auto-completion
- 🔄 Catch-all default for free text queries to LLM

### Future Enhancements
- 📋 Log file analysis and threat detection
- 🔍 Network scanning and vulnerability assessment
- 📊 Security dashboards and reports
- 🔐 Integration with security APIs (Shodan, VirusTotal, etc.)
- 🤝 Multi-agent collaboration
- 📚 Knowledge base and security playbooks

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

MIT License - see LICENSE file for details

## 🙏 Acknowledgments

- [Typer](https://typer.tiangolo.com/) - CLI framework
- [typer-shell](https://github.com/FergusFettes/typer-shell) - Interactive shell support
- [Rich](https://rich.readthedocs.io/) - Beautiful terminal output
- [Ollama](https://ollama.ai/) - Local LLM runtime

## 📞 Support

For issues, questions, or suggestions:
- Open an issue on [GitHub](https://github.com/nhudson99/neo-levi/issues)
- Check the documentation
- Review existing discussions

---

**Stay secure!** 🛡️
