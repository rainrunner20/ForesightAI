@echo off
cd /d "%~dp0"
if exist ".venv\Scripts\python.exe" (".venv\Scripts\python.exe" -m demo_lab.server) else (py -3 -m demo_lab.server)
pause
