@echo off
cd /d "%~dp0"
if not exist gateway\config.json (
 echo Copiare e compilare gateway\config.example.json come config.json
 pause
 exit /b 1
)
if not exist .venv\Scripts\python.exe py -3 -m venv .venv
.venv\Scripts\python.exe -m pip install -r gateway\requirements.txt
if errorlevel 1 exit /b 1
.venv\Scripts\python.exe gateway\server.py
pause
