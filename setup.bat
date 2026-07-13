@echo off
setlocal EnableExtensions
cd /d "%~dp0"

echo ============================================
echo  Project setup (demo + live camera/mic)
echo ============================================

set "PY_CMD="
set "PY_OK=0"

where py >nul 2>nul
if %ERRORLEVEL%==0 (
  py -3 -c "import sys; raise SystemExit(0 if sys.version_info >= (3,10) else 1)" >nul 2>nul
  if %ERRORLEVEL%==0 (
    set "PY_CMD=py -3"
    set "PY_OK=1"
  )
)

if "%PY_OK%"=="0" (
  where python >nul 2>nul
  if %ERRORLEVEL%==0 (
    python -c "import sys; raise SystemExit(0 if sys.version_info >= (3,10) else 1)" >nul 2>nul
    if %ERRORLEVEL%==0 (
      set "PY_CMD=python"
      set "PY_OK=1"
    )
  )
)

if "%PY_OK%"=="1" (
  echo Found Python: %PY_CMD%
  echo Installing packages from requirements.txt ...
  %PY_CMD% -m pip install --user -r requirements.txt
  if exist generate_samples.py (
    echo Creating/refreshing sample data...
    %PY_CMD% generate_samples.py
  )
  echo.
  echo Python setup: SUCCESS
  echo Run:  %PY_CMD% main.py
  echo Modes: 1 Demo  2 File/Text  3 Camera live  4 Mic live  5 Quit
) else (
  echo Python setup: FAILED
  echo Install Python 3.10+ from https://www.python.org/downloads/
  echo Check "Add python.exe to PATH" and disable Store app aliases.
)

where Rscript >nul 2>nul
if %ERRORLEVEL%==0 (
  if exist r_packages.txt (
    for /f "usebackq delims=" %%P in ("r_packages.txt") do (
      Rscript -e "if (!requireNamespace('%%P', quietly=TRUE)) install.packages('%%P', repos='https://cloud.r-project.org')"
    )
  )
  echo R setup: SUCCESS
) else (
  echo R setup: SKIPPED (optional)
)

echo ============================================
pause
endlocal
