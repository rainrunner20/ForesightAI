@echo off
setlocal
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  echo ForesightAI Python environment not found. See README.md.
  pause
  exit /b 1
)
:menu
echo.
echo ForesightAI Research Launcher
echo 1. Show saved progress
echo 2. Run or resume Notebook 10
echo 3. Run or resume Notebook 10 and shut down after verified export
echo 4. Exit
choice /c 1234 /n /m "Choose: "
if errorlevel 4 exit /b 0
if errorlevel 3 goto shutdown
if errorlevel 2 goto run
if errorlevel 1 goto status
goto menu
:status
".venv\Scripts\python.exe" -u run_research.py status
goto menu
:run
".venv\Scripts\python.exe" -u run_research.py run
pause
exit /b
:shutdown
".venv\Scripts\python.exe" -u run_research.py run --shutdown
pause
exit /b
