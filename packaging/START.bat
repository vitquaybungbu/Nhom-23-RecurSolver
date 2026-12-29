@echo off
setlocal
cd /d "%~dp0"
title RecurSolver - Launcher

if not exist ".venv\Scripts\python.exe" (
    echo Please run INSTALL.bat first.
    pause
    exit /b 1
)

if not exist "frontend\dist\index.html" (
    echo Frontend build is missing.
    echo Please run INSTALL.bat first.
    pause
    exit /b 1
)

echo Starting backend...
start "RecurSolver Backend" /D "%~dp0backend" "%~dp0.venv\Scripts\python.exe" -m uvicorn app.main:app --host 127.0.0.1 --port 8000

echo Starting frontend...
start "RecurSolver Frontend" /D "%~dp0frontend" cmd /k "npm.cmd run preview -- --host 127.0.0.1 --port 4173 --strictPort"

timeout /t 5 /nobreak >nul

start "" "http://127.0.0.1:4173"

echo.
echo RecurSolver launched.
echo Close both server windows to stop the application.
pause
