@echo off
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  py -3.13 -m venv .venv
  if errorlevel 1 (
    echo Installez Python 3.13 avec son lanceur Windows.
    pause
    exit /b 1
  )
)
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 (
  pause
  exit /b 1
)
set "ZIDLY_ENV="
".venv\Scripts\python.exe" tester_neon.py
set "ZIDLY_EXIT=%ERRORLEVEL%"
pause
exit /b %ZIDLY_EXIT%
