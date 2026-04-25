@echo off
REM ============================================================
REM  start.bat  -  Minecraft Server launcher (Windows)
REM
REM  FIRST TIME?  Run setup from the project root:
REM    python scripts\setup.py
REM
REM  Setup will regenerate this file with your RAM settings.
REM ============================================================

title Minecraft Server

cd /d "%~dp0"

if not exist "paper.jar" (
    echo.
    echo  ERROR: paper.jar is missing.
    echo  Run:   python scripts\setup.py   from the project root.
    echo.
    pause
    exit /b 1
)

echo.
echo  Run setup first:  python scripts\setup.py
echo.
pause
