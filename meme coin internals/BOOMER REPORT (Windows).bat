@echo off
REM Double-click to see what the recorded data says about boomers so far.
cd /d "%~dp0app"
if not exist .venv ( echo Run START first ^(it sets things up^). & pause & exit /b 1 )
.venv\Scripts\python ..\research\boomer_report.py %*
pause
