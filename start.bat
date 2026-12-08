@echo off
setlocal

rem Start the Make a Wrapped Flask app on Windows.
rem Usage: start.bat [host] [port]

set "FLASK_DEBUG=0"
set "HOST=%~1"
if "%HOST%"=="" set "HOST=0.0.0.0"
set "PORT=%~2"
if "%PORT%"=="" set "PORT=5000"

echo Starting Flask server on %HOST%:%PORT%...
python "%~dp0wrapped-fm.py" %HOST% %PORT%
