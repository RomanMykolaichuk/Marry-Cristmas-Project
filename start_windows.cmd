@echo off
setlocal
cd /d "%~dp0"
where py >nul 2>&1
if errorlevel 1 (
    echo Python launcher not found. Install Python 3.12 and the Python launcher.
    pause
    exit /b 1
)
py -3.12 scripts\setup_and_start.py
set "RESULT=%ERRORLEVEL%"
if not "%RESULT%"=="0" pause
exit /b %RESULT%
