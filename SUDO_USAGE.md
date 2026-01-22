# Using Neo Leviathan with Sudo

The command has been renamed from `nl` to `neo-levi` to avoid conflicts with the system's `nl` (number lines) utility. This allows you to use Neo Leviathan with sudo privileges when needed.

## Quick Reference

### Regular Usage (no sudo)
```bash
source .venv/bin/activate
neo-levi tools                    # Check tools
neo-levi chat "security question" # Chat with AI
neo-levi run ls -la               # Run commands
```

### With Sudo (for privileged operations)
```bash
source .venv/bin/activate
sudo $(which neo-levi) tools --install-missing  # Install tools
sudo $(which neo-levi) run netstat -tulpn       # Run privileged commands
```

## Why the Name Change?

- **Old:** `nl` (conflicted with Unix `nl` command)
- **New:** `neo-levi` (unique, can be used with sudo)

When you run `sudo nl`, the system would use `/usr/bin/nl` (the line numbering utility) instead of your Neo Leviathan installation. With `neo-levi`, there's no conflict.

## Installing Tools

Most security tools require sudo privileges to install. Neo Leviathan handles this intelligently:

### Option 1: Let neo-levi handle sudo (Recommended)
```bash
# Activate venv first
source .venv/bin/activate

# Run without sudo - it will invoke sudo internally when needed
neo-levi tools --install-missing
```

This approach:
- ✅ Prompts for sudo password only when needed
- ✅ Installs tools one by one with progress feedback
- ✅ Continues on errors (doesn't stop if one tool fails)

### Option 2: Run neo-levi with sudo
```bash
# Activate venv first
source .venv/bin/activate

# Use sudo with full path
sudo $(which neo-levi) tools --install-missing
```

This approach:
- ✅ Works when you need full root privileges throughout
- ✅ Good for batch installations
- ⚠️ Runs the entire process as root

## Setting Up a Permanent Alias

Add to `~/.bashrc` for easy access from anywhere:

```bash
# Add the alias
echo 'alias neo-levi="/mnt/c/Users/natha/repos/neo-leviathan/neo-levi/.venv/bin/neo-levi"' >> ~/.bashrc

# Reload configuration
source ~/.bashrc

# Now use from anywhere
neo-levi tools
cd ~ && neo-levi chat "how do I secure SSH?"
```

## Creating a Sudo-Friendly Wrapper (Optional)

For even easier sudo usage, create a wrapper script:

```bash
sudo tee /usr/local/bin/neo-levi << 'EOF' > /dev/null
#!/bin/bash
/mnt/c/Users/natha/repos/neo-leviathan/neo-levi/.venv/bin/neo-levi "$@"
EOF

sudo chmod +x /usr/local/bin/neo-levi
```

Now you can use:
```bash
neo-levi tools              # Regular usage
sudo neo-levi tools --install-missing  # With sudo
```

## Example: Full Tool Installation

```bash
# Step 1: Activate virtual environment
cd /mnt/c/Users/natha/repos/neo-leviathan/neo-levi
source .venv/bin/activate

# Step 2: Install all missing tools (prompts for sudo as needed)
neo-levi tools --install-missing

# Step 3: Verify installation
neo-levi tools
```

## Common Use Cases

### Security Scanning (needs sudo for some operations)
```bash
source .venv/bin/activate
sudo $(which neo-levi) run nmap -sS -sV 192.168.1.0/24
sudo $(which neo-levi) run tcpdump -i eth0 -n
```

### System Hardening Checks
```bash
source .venv/bin/activate
sudo $(which neo-levi) run lynis audit system
sudo $(which neo-levi) run rkhunter --check
```

### Non-Privileged Operations
```bash
source .venv/bin/activate
neo-levi chat "Explain SSH key authentication"
neo-levi run testssl.sh https://example.com
neo-levi config-info
```

## Troubleshooting

### "neo-levi: command not found"
```bash
# Either activate the virtual environment
source /mnt/c/Users/natha/repos/neo-leviathan/neo-levi/.venv/bin/activate

# Or use the full path
/mnt/c/Users/natha/repos/neo-leviathan/neo-levi/.venv/bin/neo-levi
```

### "sudo: neo-levi: command not found"
```bash
# Use $(which neo-levi) to get the full path
source .venv/bin/activate
sudo $(which neo-levi) tools

# Or provide the absolute path
sudo /mnt/c/Users/natha/repos/neo-leviathan/neo-levi/.venv/bin/neo-levi tools
```

### Tool installation fails with permission errors
```bash
# Make sure to run with sudo or let neo-levi invoke sudo
neo-levi tools --install-missing  # Will prompt for sudo when needed
```

---

**Quick Start:** `source .venv/bin/activate && neo-levi tools --install-missing`
