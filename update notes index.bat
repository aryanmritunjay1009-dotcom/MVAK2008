@echo off
echo ========================================
echo MAA VIDYADAYINI ADHAYAN KENDRA
echo Automating Notes Index...
echo ========================================
echo.

PowerShell -NoProfile -ExecutionPolicy Bypass -File "%~dp0build_notes.ps1"

echo.
pause
