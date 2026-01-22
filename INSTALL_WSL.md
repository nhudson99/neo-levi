# Neo Leviathan for WSL (Linux)

Quick installation and setup for Windows Subsystem for Linux (WSL).

## Prerequisites

- WSL 2 installed on Windows
- Python 3.10+ in your WSL environment
- `pip` package manager

## Installation

### 1. Clone or Copy the Repository

From your WSL terminal:

```bash
cd ~
git clone https://github.com/nhudson99/neo-levi.git
cd neo-levi
```

Or if you already have it:

```bash
cd ~/neo-levi
```

### 2. Create a Virtual Environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install --upgrade pip setuptools wheel
pip install -e .
```

This installs Neo Leviathan and all dependencies (typer, typer-shell, rich, pydantic, requests).

### 4. Configure Ollama URL

Create the config directory and .env file:

```bash
mkdir -p ~/.neo-leviathan
cat > ~/.neo-leviathan/.env << 'EOF'
NL_OLLAMA_URL=http://192.168.1.191:11434
NL_DEFAULT_MODEL=qwen2.5:14b-instruct-q5_K_M
NL_OLLAMA_TIMEOUT=300
EOF
```

**Note:** Replace `192.168.1.191` with your Ollama server's actual IP if different.

## Usage

### Launch Interactive Shell

```bash
neo-levi
```

### Chat with LLM (Interactive Mode)

```bash
neo-levi chat
```

Type your questions at the `(chat) >` prompt. Type `exit` to quit.

### Chat with a Single Question

```bash
neo-levi chat "How do I audit SSH configuration?"
```

### Check Available Tools

```bash
neo-levi tools
```

### Run a Shell Command

```bash
neo-levi run netstat -an
neo-levi run nmap -sV 127.0.0.1
```

### View Configuration

```bash
neo-levi config-info
```

## Common Tasks

### Install Security Tools

```bash
sudo apt-get update
sudo apt-get install -y nmap lynis testssl.sh whatweb pandoc

# For Python packages
pip install sslyze ssh-audit
```

### Update the Ollama URL

Edit `~/.neo-leviathan/.env`:

```bash
nano ~/.neo-leviathan/.env
```

Or set via environment variable:

```bash
export NL_OLLAMA_URL=http://your-ollama-server:11434
nl chat
```

### Run as a Systemd Service (Optional)

Create `/etc/systemd/user/nl-shell.service`:

```ini
[Unit]
Description=Neo Leviathan Security Shell
After=network-online.target

[Service]
Type=simple
ExecStart=/home/YOUR_USER/neo-levi/.venv/bin/nl
Restart=on-failure
RestartSec=10

[Install]
WantedBy=default.target
```

Enable and start:

```bash
systemctl --user daemon-reload
systemctl --user enable nl-shell
systemctl --user start nl-shell
```

## Troubleshooting

### Connection Error to Ollama

```
Error: Could not connect to Ollama at http://192.168.1.191:11434
```

**Solution:** 
- Verify Ollama is running on the specified server.
- Check the IP address in `~/.neo-leviathan/.env`.
- Ensure WSL can reach the host network (usually automatic on WSL 2).

### Model Not Found

```
Error: model 'qwen2.5:14b-instruct-q5_K_M' not found
```

**Solution:**
- Check available models on your Ollama server:
  ```bash
  curl http://192.168.1.191:11434/api/tags | python3 -m json.tool
  ```
- Update `NL_DEFAULT_MODEL` in `~/.neo-leviathan/.env` to an available model name.

### Permission Denied on Commands

Some security tools require elevated privileges. Run as root:

```bash
sudo nl run lynis audit system
```

Or use `sudo` within the shell:

```bash
nl
(NL) > run sudo iptables -L
```

## Next Steps

- Read the main [README.md](README.md) for full feature documentation.
- Check `nl help` for all available commands.
- Ask the LLM for guidance: `nl chat "What are the best practices for hardening Linux?"`

