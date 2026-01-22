# Neo Leviathan - Platform-Specific Installation Guides

Neo Leviathan runs on Windows, Linux, WSL, and macOS. Choose your platform below.

## Quick Links

- **🪟 [Windows](README.md)** — Main Windows setup guide
- **🐧 [Linux / WSL (Quick Start)](QUICKSTART_LINUX.md)** — Get running in 5 minutes
- **🐧 [Linux / WSL (Detailed)](LINUX_WSL.md)** — Comprehensive setup and troubleshooting
- **🐧 [WSL Specific](INSTALL_WSL.md)** — WSL-to-Ollama connection guide
- **🔧 [Cross-Platform Architecture](CROSS_PLATFORM.md)** — How we maintain one codebase for all OS

## 30-Second Setup

### Windows (PowerShell)

```powershell
git clone https://github.com/nhudson99/neo-levi.git
cd neo-levi
python -m venv .venv
.\.venv\Scripts\activate.ps1
pip install -e .
nl
```

### Linux / WSL (Bash)

```bash
git clone https://github.com/nhudson99/neo-levi.git
cd neo-levi
chmod +x setup-wsl.sh
./setup-wsl.sh
source .venv/bin/activate
nl
```

### macOS (Bash)

```bash
git clone https://github.com/nhudson99/neo-levi.git
cd neo-levi
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
nl
```

## What Each Guide Covers

### [QUICKSTART_LINUX.md](QUICKSTART_LINUX.md) ⭐ Start here for WSL

- 30-second automated setup
- Manual installation steps
- How to configure Ollama from WSL
- First commands to try
- Common troubleshooting

### [LINUX_WSL.md](LINUX_WSL.md) 📚 Detailed Linux/WSL guide

- Full installation walkthrough
- WSL 2 host IP discovery
- Installing security tools on Linux
- Advanced configuration
- Running as a systemd service
- Complete troubleshooting

### [INSTALL_WSL.md](INSTALL_WSL.md) 🎯 WSL-specific setup

- Prerequisites for WSL
- Virtual environment setup
- Configuration with .env
- Common tasks and workflows
- Edge cases and fixes

### [CROSS_PLATFORM.md](CROSS_PLATFORM.md) 🔧 Architecture deep-dive

- How we maintain one codebase for Windows, Linux, macOS
- Platform detection logic
- Package manager detection (Chocolatey, apt, brew)
- Filesystem and path handling
- Dependency matrix
- Testing across platforms

### [README.md](README.md) 📖 Main documentation

- Full feature overview
- Windows setup
- All available commands
- Configuration reference
- Contributing guide

## Platform Comparison

| Feature | Windows | Linux/WSL | macOS |
|---------|---------|-----------|-------|
| Shell | PowerShell/cmd | bash/zsh | bash/zsh |
| Package Manager | Chocolatey | apt / pip | Homebrew |
| Python | 3.10+ | 3.10+ | 3.10+ |
| Ollama Integration | ✅ | ✅ | ✅ |
| Security Tools | 13/15 | 15/15 | 14/15 |
| Admin Detection | ✅ | ✅ (root) | ✅ (root) |

## System Requirements

- **Python:** 3.10 or higher
- **pip:** Latest version (run `pip install --upgrade pip`)
- **Virtual Environment:** Recommended (included in Python 3.10+)
- **Disk Space:** ~500 MB (including dependencies and virtual environment)
- **Memory:** Minimal (runs efficiently on 2GB+ systems)

## First Time?

1. **Read [QUICKSTART_LINUX.md](QUICKSTART_LINUX.md)** if you're on WSL
2. **Read [README.md](README.md)** if you're on Windows
3. **Follow the setup script** — it handles everything
4. **Run `nl chat`** — start asking security questions!

## Troubleshooting by Platform

### "Python 3.10+ required"

**Windows:**
```powershell
python --version
# If < 3.10, download from https://www.python.org/
```

**Linux/WSL:**
```bash
python3.11 -m venv .venv
source .venv/bin/activate
```

### "Could not connect to Ollama"

1. Verify Ollama is running on target machine
2. Check the URL in `~/.neo-leviathan/.env` (or `.env` in repo)
3. On WSL: Use the Windows host IP, not localhost

See [LINUX_WSL.md](LINUX_WSL.md#troubleshooting) for WSL-specific steps.

### "Command: nl not found"

**Windows:**
Ensure `.venv` is in the repo. Activate with:
```powershell
.\.venv\Scripts\activate.ps1
```

**Linux/WSL/macOS:**
```bash
source .venv/bin/activate
# Or create an alias in ~/.bashrc
```

## Next Steps

1. **Choose your platform** above and follow the setup guide
2. **Configure Ollama** — set `NL_OLLAMA_URL` in `~/.neo-leviathan/.env`
3. **Launch the shell** — run `nl`
4. **Start chatting** — type `chat` in the shell

For more details, see:
- Architecture & design: [CROSS_PLATFORM.md](CROSS_PLATFORM.md)
- Features & commands: [README.md](README.md)
- Contributing: [README.md](README.md#Contributing)

Happy hacking! 🛡️

