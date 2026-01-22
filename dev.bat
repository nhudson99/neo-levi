@echo off
REM Development helper script for Neo Leviathan (Windows batch version)

if "%1"=="" goto help
if "%1"=="help" goto help
if "%1"=="install" goto install
if "%1"=="test" goto test
if "%1"=="run" goto run
if "%1"=="version" goto version
goto help

:help
echo.
echo Neo Leviathan Development Helper
echo =================================
echo.
echo Usage: dev.bat ^<command^>
echo.
echo Commands:
echo   install      Install/reinstall the package
echo   test         Run the test suite
echo   run          Start the interactive shell
echo   version      Show installed version
echo   help         Show this help message
echo.
goto end

:install
echo Installing Neo Leviathan...
.\.venv\Scripts\pip.exe install -e .
goto end

:test
echo Running tests...
.\.venv\Scripts\python.exe test_installation.py
goto end

:run
echo Starting Neo Leviathan shell...
.\.venv\Scripts\nl.exe
goto end

:version
.\.venv\Scripts\nl.exe --version
goto end

:end
