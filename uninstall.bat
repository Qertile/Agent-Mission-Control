@echo off
rem Double-click to remove Agent Mission Control from this PC. See uninstall.ps1 for what it removes.
rem Run from outside this folder, so the folder can be deleted at the end; pause and exit on
rem one line, as this file is gone by then.
cd /d "%TEMP%"
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0uninstall.ps1"
pause & exit /b
