@echo off
setlocal
cd /d "%~dp0"
py -3.12 -c "import sys" >nul 2>&1
if errorlevel 1 goto use_python
py -3.12 -B run_courier.py %*
goto finished

:use_python
python -c "import sys; sys.exit(sys.version_info < (3, 12))"
if errorlevel 1 (
    echo Install Python 3.12 or newer from https://www.python.org/downloads/ and try again.
    pause
    exit /b 1
)
python -B run_courier.py %*

:finished
if errorlevel 1 (
    pause
    exit /b 1
)
exit /b 0
