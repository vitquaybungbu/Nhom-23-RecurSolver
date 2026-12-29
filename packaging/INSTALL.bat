@echo off
setlocal
cd /d "%~dp0"
title RecurSolver - Installation

echo [1/4] Checking Python...
python --version
if errorlevel 1 goto error

echo [2/4] Checking Node.js...
node --version
if errorlevel 1 goto error

echo [3/4] Installing backend...
python -m venv .venv
if errorlevel 1 goto error

".venv\Scripts\python.exe" -m pip install -e backend
if errorlevel 1 goto error

echo [4/4] Installing and building frontend...
pushd frontend
call npm.cmd ci
if errorlevel 1 goto error
call npm.cmd run build
if errorlevel 1 goto error
popd

echo.
echo Installation completed successfully.
echo Run START.bat to open RecurSolver.
pause
exit /b 0

:error
echo.
echo Installation failed. Check the error above.
pause
exit /b 1
