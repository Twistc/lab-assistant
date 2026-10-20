@echo off
setlocal
chcp 65001 >nul
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
    python -m venv .venv
    if errorlevel 1 exit /b 1
)
".venv\Scripts\python.exe" -m pip install -r requirements.lock.txt
if errorlevel 1 exit /b 1
".venv\Scripts\python.exe" scripts\bootstrap.py
if errorlevel 1 exit /b 1
echo Setup complete. Run start.bat to open the personal agent.
