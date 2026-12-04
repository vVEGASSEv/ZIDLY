@echo off
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (echo Lancez d'abord INSTALLER_ET_DEMARRER_WINDOWS.bat & pause & exit /b 1)
".venv\Scripts\python.exe" backup.py
pause
