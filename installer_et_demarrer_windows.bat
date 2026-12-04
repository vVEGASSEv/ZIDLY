@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo ===========================================
echo    ZIDLY - Installation locale Windows
echo ===========================================
where py >nul 2>nul
if %errorlevel%==0 (set "PY=py") else (set "PY=python")
if not exist ".venv\Scripts\python.exe" (
  %PY% -m venv .venv
  if errorlevel 1 (echo Python introuvable. Installez Python 3.11+ & pause & exit /b 1)
)
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 (echo Installation impossible. Verifiez votre connexion Internet. & pause & exit /b 1)
if not exist "instance\zidly.sqlite3" (
  ".venv\Scripts\python.exe" app.py --seed-demo
  if errorlevel 1 (echo Creation de la demo impossible. & pause & exit /b 1)
)
echo.
echo Ouvrez http://127.0.0.1:8000 dans votre navigateur.
echo Pour arreter le serveur : Ctrl+C.
start "" "http://127.0.0.1:8000"
".venv\Scripts\python.exe" app.py
pause
