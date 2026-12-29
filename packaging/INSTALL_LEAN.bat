@echo off
setlocal
cd /d "%~dp0"
title RecurSolver - Optional Lean setup
where lake >nul 2>nul
if errorlevel 1 goto error
pushd lean4
call lake --version
if errorlevel 1 goto failed
call lake exe cache get
if errorlevel 1 goto failed
call lake build
if errorlevel 1 goto failed
popd
echo Lean project built successfully. Restart RecurSolver if it is running.
pause
exit /b 0
:failed
popd
:error
echo Lean setup failed. Install Elan and ensure the pinned Lean 4.19.0 toolchain is available.
pause
exit /b 1
