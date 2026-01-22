#!/usr/bin/env pwsh
# Development helper script for Neo Leviathan

param(
    [Parameter(Position=0)]
    [string]$Command = "help"
)

$VenvPath = Join-Path $PSScriptRoot ".venv"
$NlExe = Join-Path $VenvPath "Scripts" "nl.exe"
$PythonExe = Join-Path $VenvPath "Scripts" "python.exe"
$PipExe = Join-Path $VenvPath "Scripts" "pip.exe"

function Show-Help {
    Write-Host ""
    Write-Host "🛡️  Neo Leviathan Development Helper" -ForegroundColor Cyan
    Write-Host "=================================" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "Usage: .\dev.ps1 <command>" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "Commands:" -ForegroundColor Green
    Write-Host "  install      Install/reinstall the package in editable mode"
    Write-Host "  test         Run the test suite"
    Write-Host "  run          Start the interactive shell"
    Write-Host "  version      Show installed version"
    Write-Host "  clean        Clean build artifacts and cache"
    Write-Host "  deps         Install/update dependencies"
    Write-Host "  help         Show this help message"
    Write-Host ""
    Write-Host "Examples:" -ForegroundColor Magenta
    Write-Host "  .\dev.ps1 install"
    Write-Host "  .\dev.ps1 run"
    Write-Host "  .\dev.ps1 test"
    Write-Host ""
}

function Install-Package {
    Write-Host "📦 Installing Neo Leviathan in editable mode..." -ForegroundColor Cyan
    & $PipExe install -e .
    if ($LASTEXITCODE -eq 0) {
        Write-Host "✅ Installation successful!" -ForegroundColor Green
    } else {
        Write-Host "❌ Installation failed!" -ForegroundColor Red
    }
}

function Run-Tests {
    Write-Host "🧪 Running test suite..." -ForegroundColor Cyan
    & $PythonExe test_installation.py
}

function Run-Shell {
    Write-Host "🚀 Starting Neo Leviathan interactive shell..." -ForegroundColor Cyan
    Write-Host ""
    & $NlExe
}

function Show-Version {
    Write-Host "📌 Neo Leviathan Version:" -ForegroundColor Cyan
    & $NlExe --version
}

function Clean-Artifacts {
    Write-Host "🧹 Cleaning build artifacts..." -ForegroundColor Cyan
    
    # Remove Python cache
    Get-ChildItem -Path . -Include __pycache__ -Recurse -Force | Remove-Item -Recurse -Force
    Get-ChildItem -Path . -Include *.pyc -Recurse -Force | Remove-Item -Force
    
    # Remove build directories
    if (Test-Path "build") { Remove-Item -Recurse -Force "build" }
    if (Test-Path "dist") { Remove-Item -Recurse -Force "dist" }
    if (Test-Path "*.egg-info") { Remove-Item -Recurse -Force "*.egg-info" }
    
    Write-Host "✅ Cleanup complete!" -ForegroundColor Green
}

function Install-Dependencies {
    Write-Host "📥 Installing/updating dependencies..." -ForegroundColor Cyan
    & $PipExe install --upgrade typer typer-shell rich pydantic pydantic-settings
    if ($LASTEXITCODE -eq 0) {
        Write-Host "✅ Dependencies updated!" -ForegroundColor Green
    } else {
        Write-Host "❌ Dependency installation failed!" -ForegroundColor Red
    }
}

# Main script logic
switch ($Command.ToLower()) {
    "install" { Install-Package }
    "test" { Run-Tests }
    "run" { Run-Shell }
    "version" { Show-Version }
    "clean" { Clean-Artifacts }
    "deps" { Install-Dependencies }
    "help" { Show-Help }
    default {
        Write-Host "❌ Unknown command: $Command" -ForegroundColor Red
        Write-Host ""
        Show-Help
    }
}
