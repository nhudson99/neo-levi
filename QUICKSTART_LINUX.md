# Neo Leviathan - Linux/WSL Quick Start

Neo Leviathan is **fully cross-platform** and works on Windows, Linux, and macOS. This guide gets you up and running on Linux or WSL in 5 minutes.

## 30-Second Setup

```bash
git clone https://github.com/nhudson99/neo-levi.git
cd neo-levi
chmod +x setup-wsl.sh
./setup-wsl.sh
source .venv/bin/activate
neo-levi
```

## What You Get

- **Interactive cybersecurity shell** — access to `run`, `chat`, `tools`, and more
- **AI-powered security guidance** — ask the LLM anything about defensive security
- **Cross-platform compatibility** — Windows, Linux, WSL, macOS
- **Real-time command execution** — stream outputs from security scans and diagnostics
- **Tool management** — check, install, and verify security tools

## System Requirements

- **Python 3.10+** (3.11+ recommended)
- **pip** package manager
- **5 minutes** to set up

## Installation

### Option 1: Automated (Recommended)

```bash
git clone https://github.com/nhudson99/neo-levi.git
cd neo-levi
./setup-wsl.sh
```

### Option 2: Manual

```bash
# Clone the repo
git clone https://github.com/nhudson99/neo-levi.git
cd neo-levi

# Create virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install
pip install --upgrade pip
pip install -e .

# Configure
mkdir -p ~/.neo-leviathan
cat > ~/.neo-leviathan/.env << 'EOF'
NL_OLLAMA_URL=http://192.168.1.191:11434
NL_DEFAULT_MODEL=qwen2.5:14b-instruct-q5_K_M
NL_OLLAMA_TIMEOUT=300
EOF
```

## First Steps

### 1. Launch the Shell

```bash
source .venv/bin/activate
nl
```

You'll see:

```
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃                             Neo Leviathan                              ┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛

Welcome to the Neo Leviathan interactive cybersecurity shell!

(NL) >
```

### 2. Chat with the LLM

```
(NL) > chat
```

This enters interactive chat mode. Ask your security questions:

```
(chat) > How do I check for open SSH ports?
```

The LLM will respond with step-by-step guidance including suggested commands.

### 3. Run Security Commands

```
(NL) > run netstat -an
(NL) > run nmap -sV 127.0.0.1
```

Output streams in real-time.

### 4. Check Available Tools

```
(NL) > tools
```

Shows availability status of 15 security tools (nmap, lynis, testssl.sh, etc.).

## Common Commands

```bash
# Single-shot chat (no interactive loop)
nl chat "Explain SSH hardening best practices"

# Run a command and capture output
nl run sudo lynis audit system

# See what tools are available
nl tools

# View current configuration
nl config-info

# Get help on all commands
nl help
```

## Configuring Ollama for WSL

### If Ollama Runs on Windows Host

1. Find the Windows IP from WSL:
   ```bash
   ip route show | grep default | awk '{print $3}'
   ```

2. Update `~/.neo-leviathan/.env`:
   ```bash
   NL_OLLAMA_URL=http://<WINDOWS_IP>:11434
   ```

3. Test:
   ```bash
   curl http://<WINDOWS_IP>:11434/api/tags
   ```

### If Ollama Runs on Native Linux

```bash
echo "NL_OLLAMA_URL=http://localhost:11434" >> ~/.neo-leviathan/.env
```

## Installing Security Tools

```bash
# Install via apt
sudo apt-get update
sudo apt-get install -y nmap lynis whatweb pandoc jq tcpdump

# Install via pip
pip install sslyze ssh-audit

# Verify
nl tools
```

## Troubleshooting

### "Could not connect to Ollama"

- Verify Ollama is running: `curl http://YOUR_IP:11434/api/tags`
- Check `~/.neo-leviathan/.env` has the correct URL
- Make sure WSL can reach the host (usually automatic on WSL 2)

### "Model not found"

List available models:
```bash
curl http://YOUR_OLLAMA_IP:11434/api/tags | python3 -m json.tool
```

Update `NL_DEFAULT_MODEL` in `~/.neo-leviathan/.env`.

### "Command: nl not found"

Ensure venv is activated:
```bash
source .venv/bin/activate
```

Or create an alias in `~/.bashrc`:
```bash
alias nl='source ~/neo-levi/.venv/bin/activate && nl'
source ~/.bashrc
```

## Full Documentation

- [INSTALL_WSL.md](INSTALL_WSL.md) — Detailed WSL setup guide
- [LINUX_WSL.md](LINUX_WSL.md) — Advanced Linux/WSL topics
- [README.md](README.md) — Full feature documentation
- [Architecture](docs/ARCHITECTURE.md) — How Neo Leviathan works

## Next Steps

1. **Customize Ollama URL** — Update `~/.neo-leviathan/.env` with your setup
2. **Install security tools** — Use `nl tools` to see what's available
3. **Start chatting** — Ask the LLM for guidance on any security topic
4. **Run diagnostics** — Execute scans and audits with `nl run`

Enjoy Neo Leviathan! 🛡️

