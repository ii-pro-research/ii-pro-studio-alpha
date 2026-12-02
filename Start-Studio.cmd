@echo off
setlocal
cd /d "%~dp0"
if exist ".venv\Scripts\python.exe" goto launch

echo Setting up II PRO Studio for the first time...
py -3.12 -m venv .venv
if exist ".venv\Scripts\python.exe" goto launch
python -c "import sys; sys.exit(sys.version_info < (3, 12))"
if errorlevel 1 goto setup_failed
python -m venv .venv
if not exist ".venv\Scripts\python.exe" goto setup_failed

:launch
".venv\Scripts\python.exe" -B -m ii_pro_ui --no-docker-probe %*
if errorlevel 1 (
    pause
    exit /b 1
)
exit /b 0

:setup_failed
echo Install Python 3.12 or newer from https://www.python.org/downloads/ and try again.
pause
exit /b 1
