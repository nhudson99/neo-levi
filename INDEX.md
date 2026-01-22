# Neo Leviathan - Documentation Index

Welcome to the Neo Leviathan documentation! This file helps you navigate all the project documentation.

---

## 📚 Quick Navigation

### Getting Started
- **[QUICKSTART.md](QUICKSTART.md)** - Start here! Quick installation and usage guide
- **[README.md](README.md)** - Comprehensive project overview and documentation
- **[EXAMPLE_SESSION.md](EXAMPLE_SESSION.md)** - See what Neo Leviathan looks like in action

### For Developers
- **[DEV_SUMMARY.md](DEV_SUMMARY.md)** - Development summary, roadmap, and technical details
- **[ARCHITECTURE.md](ARCHITECTURE.md)** - System architecture, design patterns, and data flow
- **[PROJECT_COMPLETE.md](PROJECT_COMPLETE.md)** - MVP completion summary and success criteria

### Configuration Files
- **[pyproject.toml](pyproject.toml)** - Project metadata, dependencies, and build configuration
- **[.gitignore](.gitignore)** - Git ignore patterns

### Source Code
- **[nl/__init__.py](nl/__init__.py)** - Package initialization
- **[nl/cli.py](nl/cli.py)** - Main CLI application and interactive shell
- **[nl/commands.py](nl/commands.py)** - Command definitions and registration
- **[nl/config.py](nl/config.py)** - Configuration management

### Testing & Development
- **[test_installation.py](test_installation.py)** - Automated test suite
- **[dev.bat](dev.bat)** - Development helper script (Windows batch)
- **[dev.ps1](dev.ps1)** - Development helper script (PowerShell)

---

## 🎯 Documentation by Use Case

### "I want to use Neo Leviathan"
1. Read [QUICKSTART.md](QUICKSTART.md)
2. Run `pip install -e .`
3. Run `nl` to start the shell
4. Check [EXAMPLE_SESSION.md](EXAMPLE_SESSION.md) for usage examples

### "I want to understand the project"
1. Read [README.md](README.md) for overview
2. Read [PROJECT_COMPLETE.md](PROJECT_COMPLETE.md) for current status
3. Check [DEV_SUMMARY.md](DEV_SUMMARY.md) for roadmap

### "I want to contribute/modify code"
1. Read [ARCHITECTURE.md](ARCHITECTURE.md) for system design
2. Study the source files in `nl/`
3. Use `dev.bat test` to run tests
4. Check [DEV_SUMMARY.md](DEV_SUMMARY.md) for roadmap

### "I want to understand how it's built"
1. Read [ARCHITECTURE.md](ARCHITECTURE.md) for design patterns
2. Study [nl/cli.py](nl/cli.py) for Typer + typer-shell usage
3. Study [nl/config.py](nl/config.py) for Pydantic settings pattern
4. Check [pyproject.toml](pyproject.toml) for build configuration

---

## 📖 Document Summaries

### User Documentation

#### README.md
- **Purpose**: Main project documentation
- **Contents**:
  - Project overview and features
  - Installation instructions (pipx, pip, dev)
  - Usage examples (interactive and command-line)
  - Configuration guide
  - Project structure
  - Development setup
  - Roadmap
  - Contributing guidelines

#### QUICKSTART.md
- **Purpose**: Get users up and running fast
- **Contents**:
  - Quick installation
  - Basic commands
  - Interactive shell usage
  - Configuration basics
  - What works in v0.1.0
  - Coming in v0.2.0
  - Troubleshooting

#### EXAMPLE_SESSION.md
- **Purpose**: Show what Neo Leviathan looks like
- **Contents**:
  - Example shell session with output
  - Command-line mode examples
  - Features demonstration
  - Next steps preview

### Developer Documentation

#### DEV_SUMMARY.md
- **Purpose**: Development overview and planning
- **Contents**:
  - Project overview
  - What was built (MVP features)
  - Project structure breakdown
  - Dependencies explained
  - Testing status
  - Roadmap (v0.2.0, v0.3.0+)
  - Technical highlights
  - Known limitations
  - Lessons learned

#### ARCHITECTURE.md
- **Purpose**: System design documentation
- **Contents**:
  - System architecture diagram
  - Data flow diagrams (interactive and CLI modes)
  - Component responsibilities
  - External dependencies map
  - File structure
  - Extension points for future features
  - Design patterns used
  - Key design decisions

#### PROJECT_COMPLETE.md
- **Purpose**: MVP completion summary
- **Contents**:
  - Files created checklist
  - Features implemented checklist
  - Quick start commands
  - Test results
  - Visual examples of output
  - Dependencies list
  - Next steps (v0.2.0)
  - Technical highlights
  - Success criteria verification

### Source Code Documentation

#### nl/__init__.py
- **Lines**: 13
- **Purpose**: Package initialization and metadata
- **Exports**: `app` (Typer application)

#### nl/cli.py
- **Lines**: 163
- **Purpose**: Main CLI application
- **Key Functions**:
  - `print_welcome_banner()` - Welcome UI
  - `print_goodbye()` - Exit message
  - `start_shell()` - Interactive shell creation
  - `version()` - Version command
  - `config_info()` - Config display
  - `main_callback()` - Entry point logic
  - `main()` - CLI entry point

#### nl/commands.py
- **Lines**: 124
- **Purpose**: Command definitions
- **Key Functions**:
  - `register_commands(app)` - Command registration
  - `diagnose()` - Security diagnostics (stub)
  - `harden()` - Hardening recommendations (stub)
  - `chat()` - LLM chat (stub)
  - `format_security_report()` - Report formatting (stub)
  - `check_ollama_connection()` - Connection check (stub)

#### nl/config.py
- **Lines**: 66
- **Purpose**: Configuration management
- **Key Classes**:
  - `Config` - Pydantic settings model
- **Settings**:
  - `ollama_url` - Ollama API endpoint
  - `default_model` - Default LLM model
  - `prompt_style` - Shell prompt
  - `history_enabled` - Command history flag
  - `debug` - Debug mode flag
  - `config_dir` - User config directory

### Test & Development Tools

#### test_installation.py
- **Lines**: 89
- **Purpose**: Automated test suite
- **Tests**:
  - Version check
  - Help output
  - Version command
  - Config info
  - Diagnose command
  - Harden command
  - Chat command
- **Result**: All 7 tests passing ✅

#### dev.bat
- **Lines**: 46
- **Purpose**: Development helper (Windows batch)
- **Commands**:
  - `install` - Install package
  - `test` - Run tests
  - `run` - Start shell
  - `version` - Show version
  - `help` - Show help

#### dev.ps1
- **Lines**: 127
- **Purpose**: Development helper (PowerShell)
- **Commands**:
  - `install` - Install package
  - `test` - Run tests
  - `run` - Start shell
  - `version` - Show version
  - `clean` - Clean artifacts
  - `deps` - Update dependencies
  - `help` - Show help

---

## 🔍 Finding Information

### How do I...?

- **Install the project?** → [QUICKSTART.md](QUICKSTART.md) or [README.md](README.md)
- **Run the interactive shell?** → [QUICKSTART.md](QUICKSTART.md)
- **See example output?** → [EXAMPLE_SESSION.md](EXAMPLE_SESSION.md)
- **Configure Neo Leviathan?** → [README.md](README.md) or [QUICKSTART.md](QUICKSTART.md)
- **Add a new command?** → [ARCHITECTURE.md](ARCHITECTURE.md) + study [nl/commands.py](nl/commands.py)
- **Understand the architecture?** → [ARCHITECTURE.md](ARCHITECTURE.md)
- **See what's coming next?** → [DEV_SUMMARY.md](DEV_SUMMARY.md) or [PROJECT_COMPLETE.md](PROJECT_COMPLETE.md)
- **Run tests?** → [QUICKSTART.md](QUICKSTART.md) or use `dev.bat test`
- **Contribute?** → [README.md](README.md) + [ARCHITECTURE.md](ARCHITECTURE.md)

### What is...?

- **The project about?** → [README.md](README.md)
- **The current status?** → [PROJECT_COMPLETE.md](PROJECT_COMPLETE.md)
- **The architecture?** → [ARCHITECTURE.md](ARCHITECTURE.md)
- **The roadmap?** → [DEV_SUMMARY.md](DEV_SUMMARY.md)
- **Available in v0.1.0?** → [PROJECT_COMPLETE.md](PROJECT_COMPLETE.md) or [QUICKSTART.md](QUICKSTART.md)
- **Coming in v0.2.0?** → [DEV_SUMMARY.md](DEV_SUMMARY.md) or [PROJECT_COMPLETE.md](PROJECT_COMPLETE.md)

---

## 📊 Project Statistics

- **Total Files**: 14 (13 created + 1 .gitignore)
- **Total Lines of Code**: ~350 (Python)
- **Total Lines of Docs**: ~1,500+ (Markdown)
- **Dependencies**: 5 runtime, 3 dev
- **Commands**: 5 built-in, 3 security (stubs)
- **Tests**: 7 (all passing ✅)
- **Documentation Files**: 8

---

## 🏗️ Project Status

**Version**: 0.1.0 (MVP)  
**Status**: ✅ Complete and functional  
**Tests**: ✅ All passing  
**Documentation**: ✅ Comprehensive  
**Next Version**: v0.2.0 (LLM integration)  

---

## 📞 Need Help?

1. Check this index for the right document
2. Read the relevant documentation
3. Run `nl --help` for command help
4. Check [QUICKSTART.md](QUICKSTART.md) for common issues
5. Open an issue on GitHub

---

**Happy hacking! Stay secure! 🛡️**

*Last updated: v0.1.0*
