@echo off
title Scientific Calculator - Portable Runner
echo ==================================================
echo       SCIENTIFIC CALCULATOR (PORTABLE)
echo ==================================================
echo.

:: Check Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python not found. Please install Python.
    pause
    exit /b
)

echo [OK] Python detected. Starting app...
echo.

:: Run directly using system python (much faster)
python calculator.py

if %errorlevel% neq 0 (
    echo.
    echo [ERROR] Application failed to start. 
    echo Please make sure you are running this from the project folder.
    pause
)
