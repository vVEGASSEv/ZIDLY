@echo off
chcp 65001 >nul
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (echo Lancez d'abord installer_et_demarrer_windows.bat pour installer Python et les modules. & pause & exit /b 1)
".venv\Scripts\python.exe" demo_wifi.py
pause
