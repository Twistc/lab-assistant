@echo off
setlocal
call "%~dp0stop.bat"
if errorlevel 1 (
    pause
    exit /b 1
)
call "%~dp0start.bat"
