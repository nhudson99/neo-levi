#!/bin/bash
# neo-levi-wsl-setup.sh - Quick setup script for WSL

set -e

echo "Neo Leviathan WSL Setup"
echo "======================="

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 not found. Install with:"
    echo "  sudo apt-get install -y python3 python3-venv python3-pip"
    exit 1
fi

PYTHON_VERSION=$(python3 --version | cut -d' ' -f2)
echo "Python version: $PYTHON_VERSION"

# Activate venv or create it
if [ ! -d ".venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv .venv
fi

echo "Activating virtual environment..."
source .venv/bin/activate

echo "Upgrading pip..."
pip install --upgrade pip setuptools wheel

echo "Installing Neo Leviathan..."
pip install -e .

# Setup config dir
echo "Setting up config directory..."
mkdir -p ~/.neo-leviathan

if [ ! -f ~/.neo-leviathan/.env ]; then
    echo "Creating ~/.neo-leviathan/.env"
    cat > ~/.neo-leviathan/.env << 'EOF'
NL_OLLAMA_URL=http://192.168.1.191:11434
NL_DEFAULT_MODEL=qwen2.5:14b-instruct-q5_K_M
NL_OLLAMA_TIMEOUT=300
EOF
    echo "Config created. Edit ~/.neo-leviathan/.env if needed."
else
    echo "Config already exists at ~/.neo-leviathan/.env"
fi

echo ""
echo "Setup complete!"
echo ""
echo "Next steps:"
echo "  1. Activate venv: source .venv/bin/activate"
echo "  2. Launch shell: neo-levi"
echo "  3. Start chat: neo-levi chat"
echo "  4. List tools: neo-levi tools"
echo ""
echo "For help: neo-levi --help"
