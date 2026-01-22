# Running Neo Leviathan on Linux / WSL

Neo Leviathan is fully cross-platform and works seamlessly on Linux, including WSL (Windows Subsystem for Linux).

## Quick Start (WSL)

### 1. Clone the Repository

```bash
cd ~
git clone https://github.com/nhudson99/neo-levi.git
cd neo-levi
```

### 2. Run Setup Script

```bash
chmod +x setup-wsl.sh
./setup-wsl.sh
```

This will:
- Create a Python virtual environment
- Install all dependencies
- Set up `~/.neo-leviathan/.env` with default Ollama configuration

### 3. Activate and Run

```bash
source .venv/bin/activate
nl
```

## Manual Installation

If you prefer to install step-by-step:

```bash
# Install Python and pip (if needed)
sudo apt-get update
sudo apt-get install -y python3 python3-venv python3-pip

# Clone the repo
git clone https://github.com/nhudson99/neo-levi.git
cd neo-levi

# Create virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install Neo Leviathan
pip install --upgrade pip
pip install -e .

# Configure Ollama URL
mkdir -p ~/.neo-leviathan
echo "NL_OLLAMA_URL=http://192.168.1.191:11434" > ~/.neo-leviathan/.env
echo "NL_DEFAULT_MODEL=qwen2.5:14b-instruct-q5_K_M" >> ~/.neo-leviathan/.env

# Launch
nl
```

## Configuring Ollama Access from WSL

### For WSL 2 Accessing Windows Ollama

If Ollama runs on your Windows host, you need to allow WSL to reach it:

1. **Find the Windows host IP** (from WSL terminal):
   ```bash
   ip route show | grep default | awk '{print $3}'
   ```
   This typically returns something like `172.31.224.1`.

2. **Update `.env`**:
   ```bash
   nano ~/.neo-leviathan/.env
   ```
   Replace `192.168.1.191` with the IP from step 1, e.g.:
   ```
   NL_OLLAMA_URL=http://172.31.224.1:11434
   ```

3. **Verify connectivity**:
   ```bash
   curl http://172.31.224.1:11434/api/tags
   ```

### For Ollama Running on Linux/Native Host

```bash
echo "NL_OLLAMA_URL=http://localhost:11434" >> ~/.neo-leviathan/.env
```

Then test:
```bash
curl http://localhost:11434/api/tags
```

## Usage

### Interactive Shell

```bash
nl
```

Commands available:
- `chat` - Start interactive LLM chat
- `run <command>` - Execute a shell command
- `tools` - Check security tool availability
- `diagnose` - Run diagnostics (coming soon)
- `harden` - Get hardening recommendations (coming soon)
- `help` - Show all commands

### Single Commands

```bash
# Chat with a single question
nl chat "How do I audit SSH?"

# Run a security scan
nl run nmap -sV 192.168.0.1

# Check installed tools
nl tools

# View configuration
nl config-info
```

## Installing Security Tools on Linux

### Using apt-get

```bash
sudo apt-get update
sudo apt-get install -y \
  nmap \
  lynis \
  whatweb \
  pandoc \
  jq \
  tcpdump

# For testssl.sh
git clone --depth 1 https://github.com/drwetter/testssl.sh.git ~/testssl.sh
sudo ln -sf ~/testssl.sh/testssl.sh /usr/local/bin/testssl.sh
```

### Using pip

```bash
pip install sslyze ssh-audit
```

### Check Availability

```bash
nl tools
```

This will display:
- Tool status (available/missing)
- Installation hints for your platform
- Option to auto-install (if permissions allow)

## Advanced: Alias for Quick Access

Add to `~/.bashrc`:

```bash
alias nl='source ~/neo-levi/.venv/bin/activate && nl'
```

Then reload:

```bash
source ~/.bashrc
```

Now you can just type `nl` from anywhere.

## Troubleshooting

### "Python 3.10+ required"

WSL 2 with older Ubuntu may have Python 3.9. Install a newer version:

```bash
sudo apt-get install -y python3.11 python3.11-venv
python3.11 -m venv .venv
```

### "Could not connect to Ollama"

1. Verify Ollama is running on the target host.
2. Check the URL in `~/.neo-leviathan/.env`.
3. From WSL, test connectivity:
   ```bash
   curl -I http://YOUR_OLLAMA_IP:11434/api/tags
   ```

### "Model not found"

List available models:

```bash
curl http://YOUR_OLLAMA_IP:11434/api/tags | python3 -m json.tool
```

Update `NL_DEFAULT_MODEL` in `~/.neo-leviathan/.env` with an available model name.

### Permission Issues

Some tools require root. Either:

```bash
sudo nl run lynis audit system
```

Or run specific commands with `sudo`:

```bash
nl run sudo iptables -L
```

## Next Steps

- Read [INSTALL_WSL.md](INSTALL_WSL.md) for detailed WSL-specific setup.
- Check [README.md](README.md) for full feature documentation.
- Join the community and report issues on GitHub.

