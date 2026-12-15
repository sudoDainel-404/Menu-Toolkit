@echo off
rem Double-click friendly launcher: a plain double-click on main.py closes the
rem console the instant the program exits, before you can read anything. This
rem keeps the window open and tells you to install Python if it is missing.
where python >nul 2>nul
if %errorlevel% neq 0 (
    echo Python was not found on PATH.
    echo Install it from https://www.python.org/downloads/ and check "Add to PATH", then run this again.
    pause
    exit /b 1
)
python "%~dp0main.py"
pause
