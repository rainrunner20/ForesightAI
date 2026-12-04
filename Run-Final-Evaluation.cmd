@echo off
setlocal
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  echo ForesightAI Python environment not found.
  exit /b 1
)
:menu
echo.
echo ForesightAI Final11 - 1000 calls
echo 1. Prepare data and frozen plan (no GPU inference)
echo 2. Run or resume final evaluation after case review
echo 3. Show saved progress
echo 4. Exit
choice /c 1234 /n /m "Choose: "
if errorlevel 4 exit /b 0
if errorlevel 3 goto status
if errorlevel 2 goto run
if errorlevel 1 goto prepare
goto menu
:prepare
".venv\Scripts\python.exe" -c "import pyarrow"
if errorlevel 1 (
  echo Install missing Parquet support with .venv\Scripts\python.exe -m pip install pyarrow
  pause
  exit /b 1
)
".venv\Scripts\python.exe" -m research.final_evaluation prepare
if errorlevel 1 exit /b 1
echo Review notebooks\ForesightAI_Final11_results\CASE_REVIEW.md before selecting option 2.
goto menu
:run
echo Close other model kernels, Docker and GPU-heavy programs before starting.
".venv\Scripts\python.exe" -u -m research.final_evaluation run
pause
exit /b
:status
".venv\Scripts\python.exe" -m research.final_evaluation status
goto menu
