@echo off
title AI Virtual Mouse - Setup

echo ==========================================
echo      AI VIRTUAL MOUSE - FIRST TIME SETUP
echo ==========================================
echo.

echo Checking Python 3.11...
py -3.11 --version >nul 2>&1

if errorlevel 1 (
    echo.
    echo ERROR: Python 3.11 was not found.
    echo.
    echo Please install Python 3.11 64-bit from:
    echo https://www.python.org/downloads/
    echo.
    echo Make sure "Add Python to PATH" is enabled.
    pause
    exit /b 1
)

echo Python 3.11 found.
echo.

echo Creating virtual environment...
py -3.11 -m venv venv

if errorlevel 1 (
    echo.
    echo ERROR: Could not create virtual environment.
    pause
    exit /b 1
)

echo.
echo Upgrading pip...
venv\Scripts\python.exe -m pip install --upgrade pip

echo.
echo Installing required libraries...
venv\Scripts\python.exe -m pip install -r requirements.txt

if errorlevel 1 (
    echo.
    echo ERROR: Library installation failed.
    pause
    exit /b 1
)

echo.
echo ==========================================
echo          SETUP COMPLETED SUCCESSFULLY
echo ==========================================
echo.
echo You can now double-click run.bat
echo to start the AI Virtual Mouse.
echo.

pause