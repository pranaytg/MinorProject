@echo off
echo Starting JARVIS Global Hotkey System...
echo.
echo This will enable system-wide hotkeys:
echo   Shift+J: Activate JARVIS voice
echo   Shift+Ctrl+J: Quick commands
echo   Escape: Stop voice (if active)
echo.
cd /d "%~dp0"
python global_hotkey.py
pause
