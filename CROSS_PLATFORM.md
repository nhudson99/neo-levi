# Neo Leviathan - Cross-Platform Architecture

Neo Leviathan is built from the ground up to run identically on Windows, Linux, and macOS. Here's how we achieve that.

## Design Principles

1. **Pure Python with standard library** — No OS-specific libraries (except ctypes for Windows admin check)
2. **Platform-aware conditional logic** — Detect OS and choose appropriate commands
3. **Shared codebase** — One source tree works everywhere
4. **User-configurable paths** — Use `~/.neo-leviathan` for config on all platforms

## Cross-Platform Implementation

### Admin/Root Detection

**File:** `nl/commands.py` → `is_admin()`

```python
def is_admin() -> bool:
    try:
        if platform.system() == "Windows":
            import ctypes
            return bool(ctypes.windll.shell32.IsUserAnAdmin())
        else:
            import os
            return os.geteuid() == 0
    except Exception:
        return False
```

- **Windows:** Uses `ctypes.windll.shell32.IsUserAnAdmin()`
- **Linux/macOS:** Checks if `os.geteuid() == 0` (root)

### Package Manager Detection

**File:** `nl/commands.py` → `is_chocolatey_installed()`

```python
def is_chocolatey_installed() -> bool:
    if platform.system() != "Windows":
        return False
    return shutil.which("choco") is not None
```

Only checks for Chocolatey on Windows; returns False on other OSes.

### Tool Installation

**File:** `nl/commands.py` → `TOOL_SPECS`

Each tool has platform-specific install commands:

```python
{
    "name": "nmap",
    "commands": ["nmap"],
    "install": {
        "Windows": ["choco install -y nmap"],
        "Linux": ["sudo apt-get update", "sudo apt-get install -y nmap"],
        "Darwin": ["brew install nmap"],
    },
}
```

The `tools` command detects the OS and uses the appropriate install method.

### Shell Command Execution

**File:** `nl/commands.py` → `run()` command

Uses `subprocess.Popen()` which works identically across all platforms:

```python
process = subprocess.Popen(
    full_command,
    shell=True,
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    text=True,
    bufsize=1,
)
```

- On Windows: Uses `cmd.exe` (via `shell=True`)
- On Linux/macOS: Uses `/bin/sh` (via `shell=True`)
- Output streaming is identical on all platforms

### Configuration Management

**File:** `nl/config.py`

Uses `pathlib.Path` for all filesystem operations (cross-platform by design):

```python
config_dir: Path = Field(
    default_factory=lambda: Path.home() / ".neo-leviathan",
)
```

- **Windows:** `C:\Users\<username>\.neo-leviathan`
- **Linux/WSL:** `/home/<username>/.neo-leviathan`
- **macOS:** `/Users/<username>/.neo-leviathan`

Environment variable loading is identical on all platforms via Pydantic.

### Network & HTTP

**File:** `nl/commands.py` → `chat()` command

Uses `requests` library (100% cross-platform):

```python
response = requests.post(
    url,
    json=payload,
    headers=headers,
    stream=True,
    timeout=config.ollama_timeout,
)
```

Works identically on Windows, Linux, and macOS.

## Dependency Matrix

| Package | Windows | Linux | macOS | Notes |
|---------|---------|-------|-------|-------|
| typer | ✅ | ✅ | ✅ | CLI framework |
| typer-shell | ✅ | ✅ | ✅ | Interactive shell |
| rich | ✅ | ✅ | ✅ | Terminal UI |
| pydantic | ✅ | ✅ | ✅ | Config validation |
| pydantic-settings | ✅ | ✅ | ✅ | Env var loading |
| requests | ✅ | ✅ | ✅ | HTTP client |
| ctypes | ✅ (only) | N/A | N/A | Admin check |

All dependencies work on all platforms. Only `ctypes` is Windows-specific, and it's only imported inside a Windows-only code block.

## Testing Cross-Platform

### Windows (PowerShell)

```powershell
.\.venv\Scripts\nl.exe chat "Explain port scanning"
```

### Linux/WSL (Bash)

```bash
source .venv/bin/activate
nl chat "Explain port scanning"
```

### macOS (Bash)

```bash
source .venv/bin/activate
nl chat "Explain port scanning"
```

All three produce identical output and behavior.

## Filesystem Paths

The codebase uses `pathlib.Path` exclusively:

```python
# Don't do this (Windows-specific)
config_dir = "C:\\Users\\username\\.neo-leviathan"

# Do this (cross-platform)
config_dir = Path.home() / ".neo-leviathan"
```

## Shell Commands

When executing user commands, the codebase relies on platform-standard shells:

```python
# Windows
subprocess.Popen("ipconfig /all", shell=True)  # Uses cmd.exe

# Linux/macOS
subprocess.Popen("ifconfig", shell=True)       # Uses /bin/sh
```

Users are responsible for cross-platform command compatibility. For example:

- **Windows:** `ipconfig`
- **Linux:** `ifconfig` or `ip addr`
- **macOS:** `ifconfig`

## Environment Variables

All configuration uses environment variables with the `NL_` prefix, supported on all platforms:

```bash
# Windows (PowerShell)
$env:NL_OLLAMA_URL = "http://192.168.1.191:11434"

# Linux/macOS
export NL_OLLAMA_URL="http://192.168.1.191:11434"
```

## Deployment

### Package Installation

All platforms use the same `pip install` command:

```bash
pip install -e .
```

Hatchling (the build backend) is cross-platform and handles all packaging on Windows, Linux, and macOS.

### Entry Points

The `pyproject.toml` defines a single cross-platform entry point:

```toml
[project.scripts]
nl = "nl.cli:main"
```

This creates:
- **Windows:** `nl.exe` (in `.venv\Scripts\`)
- **Linux/macOS:** `nl` (in `.venv/bin/`)

## Summary

Neo Leviathan achieves cross-platform compatibility by:

1. Using only standard library and cross-platform dependencies
2. Detecting OS and choosing appropriate tools/commands
3. Using `pathlib.Path` for all filesystem operations
4. Relying on platform-standard shells for command execution
5. Supporting environment variable configuration on all platforms
6. Testing on Windows, Linux (WSL), and macOS

The result: **One codebase, three platforms, identical experience.**

