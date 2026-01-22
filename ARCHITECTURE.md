# Neo Leviathan - Architecture Overview

## System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                         User                                │
│                           │                                 │
│                           ▼                                 │
│  ┌───────────────────────────────────────────────────┐     │
│  │             Terminal (Windows/Linux/macOS)        │     │
│  └───────────────────────────────────────────────────┘     │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                    Entry Point: nl                          │
│                  (defined in pyproject.toml)                │
│                    nl.cli:main()                            │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                      nl/cli.py                              │
│  ┌────────────────────────────────────────────────┐        │
│  │  Typer App (Main CLI Application)              │        │
│  │  - Callback handler for no-command case        │        │
│  │  - Version flag handling                       │        │
│  │  - Built-in commands (version, config-info)    │        │
│  └────────────────────────────────────────────────┘        │
│                            │                                │
│         ┌──────────────────┼──────────────────┐            │
│         ▼                  ▼                  ▼            │
│  ┌────────────┐   ┌─────────────┐   ┌──────────────┐      │
│  │ Interactive│   │  Command    │   │   Version    │      │
│  │   Shell    │   │  Execution  │   │   Display    │      │
│  │ (default)  │   │             │   │              │      │
│  └────────────┘   └─────────────┘   └──────────────┘      │
└─────────────────────────────────────────────────────────────┘
         │                  │
         │                  ▼
         │         ┌─────────────────────────────────┐
         │         │      nl/commands.py             │
         │         │  ┌───────────────────────────┐  │
         │         │  │ register_commands()       │  │
         │         │  │ - diagnose               │  │
         │         │  │ - harden                 │  │
         │         │  │ - chat                   │  │
         │         │  └───────────────────────────┘  │
         │         └─────────────────────────────────┘
         │                                │
         ▼                                │
┌─────────────────────┐                  │
│   typer-shell       │                  │
│  ┌──────────────┐   │                  │
│  │ make_typer_  │   │                  │
│  │   shell()    │   │                  │
│  │              │   │                  │
│  │ REPL Loop    │   │                  │
│  │ - Read       │   │                  │
│  │ - Eval       │   │                  │
│  │ - Print      │   │                  │
│  │ - Loop       │   │                  │
│  └──────────────┘   │                  │
└─────────────────────┘                  │
         │                                │
         └────────────┬───────────────────┘
                      │
                      ▼
         ┌────────────────────────────┐
         │      nl/config.py          │
         │  ┌──────────────────────┐  │
         │  │  Config (Pydantic)   │  │
         │  │  - ollama_url        │  │
         │  │  - default_model     │  │
         │  │  - prompt_style      │  │
         │  │  - debug             │  │
         │  │  - config_dir        │  │
         │  └──────────────────────┘  │
         │           ▲                │
         │           │                │
         │  ┌────────┴──────────┐    │
         │  │  Environment      │    │
         │  │  Variables        │    │
         │  │  (.env file)      │    │
         │  └───────────────────┘    │
         └────────────────────────────┘
                      │
                      ▼
         ┌────────────────────────────┐
         │       Rich Library         │
         │  ┌──────────────────────┐  │
         │  │  Console             │  │
         │  │  - Panels            │  │
         │  │  - Markdown          │  │
         │  │  - Colors            │  │
         │  │  - Formatting        │  │
         │  └──────────────────────┘  │
         └────────────────────────────┘
                      │
                      ▼
         ┌────────────────────────────┐
         │    Terminal Output         │
         │  Beautiful, formatted UI   │
         └────────────────────────────┘
```

## Data Flow

### 1. Interactive Mode (`nl`)

```
User runs `nl`
    ↓
main_callback() - no subcommand
    ↓
start_shell()
    ↓
print_welcome_banner() → Rich Panel
    ↓
make_typer_shell(app) → typer-shell
    ↓
REPL loop starts
    ↓
User types command: "diagnose"
    ↓
typer-shell routes to app command
    ↓
diagnose() in commands.py
    ↓
console.print(Panel(...)) → Rich output
    ↓
Back to prompt
```

### 2. Command-Line Mode (`nl diagnose`)

```
User runs `nl diagnose`
    ↓
main_callback() - has subcommand
    ↓
Typer routes to diagnose command
    ↓
diagnose() in commands.py
    ↓
console.print(Panel(...)) → Rich output
    ↓
Exit
```

## Component Responsibilities

### nl/cli.py
- **Purpose**: Main entry point, shell creation, core commands
- **Responsibilities**:
  - Initialize Typer app
  - Register commands from commands.py
  - Handle --version flag
  - Create interactive shell
  - Display welcome/goodbye messages
  - Error handling

### nl/commands.py
- **Purpose**: Command definitions and registration
- **Responsibilities**:
  - Define security commands (diagnose, harden, chat)
  - Register commands with Typer app
  - Handle command-specific logic
  - Format command output with Rich

### nl/config.py
- **Purpose**: Configuration management
- **Responsibilities**:
  - Define Config model with Pydantic
  - Load from environment variables
  - Load from .env file
  - Provide defaults
  - Validate settings

### nl/__init__.py
- **Purpose**: Package initialization
- **Responsibilities**:
  - Export app
  - Define version
  - Package metadata

## External Dependencies

```
┌───────────────────────────────────────┐
│         Typer (CLI Framework)         │
│  - Command routing                    │
│  - Argument parsing                   │
│  - Help generation                    │
└───────────────────────────────────────┘
                │
                ▼
┌───────────────────────────────────────┐
│    typer-shell (Interactive REPL)     │
│  - make_typer_shell()                 │
│  - REPL loop                          │
│  - Command history                    │
└───────────────────────────────────────┘
                │
                ▼
┌───────────────────────────────────────┐
│      Rich (Terminal Formatting)       │
│  - Console                            │
│  - Panel                              │
│  - Markdown                           │
│  - Color/Style                        │
└───────────────────────────────────────┘
                │
                ▼
┌───────────────────────────────────────┐
│      Pydantic (Data Validation)       │
│  - BaseSettings                       │
│  - Field validation                   │
│  - Type checking                      │
└───────────────────────────────────────┘
```

## File Structure

```
neo-levi/
├── nl/                       # Main package
│   ├── __init__.py          # Package init, exports
│   ├── cli.py               # CLI app, shell, entry point
│   ├── commands.py          # Command definitions
│   └── config.py            # Configuration model
│
├── pyproject.toml           # Project metadata, deps, entry points
├── .gitignore              # Git ignore patterns
│
├── README.md               # Full documentation
├── QUICKSTART.md           # Quick start guide
├── EXAMPLE_SESSION.md      # Usage examples
├── DEV_SUMMARY.md          # Development summary
├── PROJECT_COMPLETE.md     # Completion summary
├── ARCHITECTURE.md         # This file
│
├── test_installation.py    # Test suite
├── dev.bat                 # Dev helper (batch)
└── dev.ps1                 # Dev helper (PowerShell)
```

## Extension Points (for v0.2.0+)

### 1. LLM Integration
```python
# In nl/llm.py (to be created)
class OllamaClient:
    def __init__(self, url: str, model: str):
        ...
    
    async def chat(self, message: str) -> str:
        ...
    
    async def stream_chat(self, message: str):
        ...
```

### 2. Security Tools
```python
# In nl/security.py (to be created)
class SecurityScanner:
    def scan_ports(self, target: str) -> ScanResult:
        ...
    
    def detect_services(self, target: str) -> list[Service]:
        ...
```

### 3. Default Command Handler
```python
# In nl/cli.py
@app.command(context_settings={"allow_extra_args": True})
def default(ctx: typer.Context, args: list[str]):
    """Handle free-text queries"""
    query = " ".join(args)
    # Forward to LLM
    ...
```

## Design Patterns Used

1. **Command Pattern**: Commands are registered and executed through Typer
2. **Factory Pattern**: `make_typer_shell()` creates shell instances
3. **Singleton Pattern**: Global `config` instance
4. **Dependency Injection**: Config passed to components
5. **Template Method**: REPL loop in typer-shell

## Key Design Decisions

1. **Typer over Click**: Better type hints, modern API
2. **Rich for UI**: Professional terminal output
3. **Pydantic for Config**: Type-safe configuration
4. **Hatchling for Build**: Modern build backend
5. **typer-shell for REPL**: Minimal code for interactive shell

---

This architecture supports:
- ✅ Easy extension with new commands
- ✅ Clean separation of concerns
- ✅ Testability
- ✅ Cross-platform compatibility
- ✅ Professional user experience
