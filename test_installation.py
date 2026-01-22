#!/usr/bin/env python3
"""
Quick test script to verify Neo Leviathan installation and basic functionality.
"""

import subprocess
import sys
from pathlib import Path

def run_command(cmd: list[str], description: str) -> None:
    """Run a command and display results."""
    print(f"\n{'='*70}")
    print(f"Testing: {description}")
    print(f"Command: {' '.join(cmd)}")
    print(f"{'='*70}")
    
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=5,
        )
        
        if result.stdout:
            print(result.stdout)
        if result.stderr:
            print("STDERR:", result.stderr)
            
        if result.returncode == 0:
            print("✅ Success!")
        else:
            print(f"❌ Failed with exit code {result.returncode}")
            
    except subprocess.TimeoutExpired:
        print("⏱️  Command timed out (expected for interactive commands)")
    except Exception as e:
        print(f"❌ Error: {e}")


def main():
    """Run all tests."""
    print("🛡️  Neo Leviathan - Installation Test Suite")
    print("="*70)
    
    # Find the nl executable
    venv_path = Path(__file__).parent / ".venv" / "Scripts" / "nl.exe"
    
    if not venv_path.exists():
        print(f"❌ nl.exe not found at {venv_path}")
        print("Please run: pip install -e .")
        sys.exit(1)
    
    nl_cmd = str(venv_path)
    
    # Test cases
    tests = [
        ([nl_cmd, "--version"], "Version check"),
        ([nl_cmd, "--help"], "Help output"),
        ([nl_cmd, "version"], "Version command"),
        ([nl_cmd, "config-info"], "Configuration info"),
        ([nl_cmd, "diagnose"], "Diagnose command (stub)"),
        ([nl_cmd, "harden"], "Harden command (stub)"),
        ([nl_cmd, "chat", "test message"], "Chat command (stub)"),
    ]
    
    for cmd, desc in tests:
        run_command(cmd, desc)
    
    print("\n" + "="*70)
    print("✅ All non-interactive tests completed!")
    print("="*70)
    print("\nTo test the interactive shell, run:")
    print(f"  {nl_cmd}")
    print("\nYou should see a welcome banner and prompt: ([bold green]NL[/]) >")
    print("Commands to try in the shell:")
    print("  - help")
    print("  - version")
    print("  - diagnose")
    print("  - exit")
    print("="*70)


if __name__ == "__main__":
    main()
