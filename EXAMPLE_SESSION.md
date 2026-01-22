# Neo Leviathan - Example Session

This file demonstrates what the interactive shell looks like when you run `nl`.

## Starting the Shell

```powershell
PS C:\Users\natha\repos\neo-leviathan\neo-levi> .\.venv\Scripts\nl.exe
```

## Expected Output

```
╭─────────────────────────────────────────────────────────────────────────╮
│                                                                         │
│  Neo Leviathan                                                          │
│                                                                         │
│  Welcome to the Neo Leviathan interactive cybersecurity shell!          │
│                                                                         │
│  Quick Start                                                            │
│  - Type help to see available commands                                  │
│  - Type exit, quit, or press Ctrl+D to exit                            │
│  - Ask questions directly (forwarded to local LLM)                      │
│                                                                         │
│  Version 0.1.0 | Ready for action                                       │
│                                                                         │
╰─────────────────────────────────────────────────────────────────────────╯

([bold green]NL[/]) > help

Usage: nl [OPTIONS] COMMAND [ARGS]...

Commands:
  diagnose     Run security diagnostics
  harden       Get hardening recommendations
  chat         Chat with local LLM
  version      Show version
  config-info  Show configuration
  exit         Exit the shell

([bold green]NL[/]) > version

Neo Leviathan version 0.1.0

([bold green]NL[/]) > diagnose

╭──────────────── Diagnose Command ─────────────────╮
│ This command is under development.                │
│                                                   │
│ Future features:                                  │
│   • Port scanning and service detection           │
│   • Vulnerability assessment                      │
│   • Security configuration review                 │
│   • Threat detection                              │
╰───────────────────────────────────────────────────╯

([bold green]NL[/]) > config-info

╭─────────── Neo Leviathan Config ───────────╮
│  • Ollama URL: http://localhost:11434      │
│  • Default Model: llama3.2                 │
│  • Config Directory: ~/.neo-leviathan      │
│  • Debug Mode: Disabled                    │
╰────────────────────────────────────────────╯

([bold green]NL[/]) > exit

Stay secure! See you next time.
```

## Command-Line Mode (Non-Interactive)

You can also run commands directly without entering the shell:

```powershell
# Quick version check
PS> nl --version
Neo Leviathan version 0.1.0

# Run a specific command
PS> nl diagnose
╭──────────── Diagnose Command ─────────────╮
│ This command is under development.        │
│ ...                                       │
╰───────────────────────────────────────────╯

# Chat command
PS> nl chat "How do I secure my SSH server?"
╭──────────── Chat ─────────────╮
│ You asked: How do I secure... │
│ LLM integration coming soon!  │
╰───────────────────────────────╯
```

## Features Demonstrated

✅ **Beautiful UI**: Rich panels, colors, and formatting  
✅ **Interactive Shell**: Persistent session with custom prompt  
✅ **Command-Line Mode**: Direct command execution  
✅ **Help System**: Built-in help and documentation  
✅ **Configuration**: Display and manage settings  
✅ **Error Handling**: Graceful handling of Ctrl+C, Ctrl+D  
✅ **Cross-Platform**: Works on Windows, Linux, macOS  

## Next Steps

In the next iteration (v0.2.0), these stub commands will be replaced with:

1. **Real LLM Integration**: Connect to Ollama for AI assistance
2. **Diagnose Command**: Actual port scanning and security checks
3. **Harden Command**: Real security hardening recommendations
4. **Default Handler**: Free-text queries forwarded to LLM
5. **History**: Command history with up/down arrows
6. **Completion**: Tab completion for commands and arguments
