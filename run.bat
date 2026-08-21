@echo off
title AI Virtual Mouse

if not exist "venv\Scripts\python.exe" (
    echo.
    echo Virtual environment not found.
    echo.
    echo Please run setup.bat first.
    echo.
    pause
    exit /b 1
)

echo Starting AI Virtual Mouse...
echo.
echo Press Q in the camera window to exit.
echo.

venv\Scripts\python.exe main.py

echo.
echo AI Virtual Mouse has stopped.
pause