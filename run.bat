@echo off
REM AI Resume Analyzer - Quick Start Script for Windows

echo.
echo ========================================
echo   AI Resume Analyzer - Quick Start
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://www.python.org/
    pause
    exit /b 1
)

echo [1/5] Checking Python installation...
python --version
echo.

REM Check if virtual environment exists
if not exist "venv" (
    echo [2/5] Creating virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo ERROR: Failed to create virtual environment
        pause
        exit /b 1
    )
    echo Virtual environment created successfully!
) else (
    echo [2/5] Virtual environment already exists
)
echo.

REM Activate virtual environment
echo [3/5] Activating virtual environment...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo ERROR: Failed to activate virtual environment
    pause
    exit /b 1
)
echo Virtual environment activated!
echo.

REM Install dependencies
echo [4/5] Installing dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)
echo Dependencies installed successfully!
echo.

REM Check if .env file exists
if not exist ".env" (
    echo [5/5] Setting up environment...
    echo.
    echo WARNING: .env file not found!
    echo.
    echo Please follow these steps:
    echo 1. Go to https://ai.google.dev/
    echo 2. Click "Get API Key"
    echo 3. Copy your API key
    echo 4. Open .env file and paste your key
    echo.
    echo Then run this script again.
    pause
    exit /b 1
) else (
    echo [5/5] Environment file found
)
echo.

REM Start the application
echo ========================================
echo   Starting AI Resume Analyzer...
echo ========================================
echo.
echo Opening http://localhost:5000 in your browser...
echo.
echo Press Ctrl+C to stop the server
echo.

timeout /t 2 >nul
start http://localhost:5000

python app.py
