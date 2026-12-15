@echo off
REM Double-click this file on Windows to start Meme Coin Internals.
cd /d "%~dp0app"
where py >nul 2>nul && (set PY=py -3) || (set PY=python)
%PY% --version >nul 2>nul || (
  echo Python 3 is not installed. Get it from https://www.python.org/downloads/ ^(tick "Add to PATH"^) then try again.
  pause & exit /b 1
)
if not exist .venv (
  echo First run: setting up ^(takes a minute^)...
  %PY% -m venv .venv || (echo Setup failed. & pause & exit /b 1)
)
.venv\Scripts\python -m pip install -q --upgrade pip >nul 2>nul
.venv\Scripts\python -m pip install -q -r requirements.txt || (echo Install failed. & pause & exit /b 1)
.venv\Scripts\python main.py
pause
