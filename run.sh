#!/bin/bash

# AI Resume Analyzer - Quick Start Script for macOS/Linux

echo ""
echo "========================================"
echo "  AI Resume Analyzer - Quick Start"
echo "========================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed"
    echo "Please install Python 3.8+ from https://www.python.org/"
    exit 1
fi

echo "[1/5] Checking Python installation..."
python3 --version
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "[2/5] Creating virtual environment..."
    python3 -m venv venv
    if [ $? -ne 0 ]; then
        echo "ERROR: Failed to create virtual environment"
        exit 1
    fi
    echo "Virtual environment created successfully!"
else
    echo "[2/5] Virtual environment already exists"
fi
echo ""

# Activate virtual environment
echo "[3/5] Activating virtual environment..."
source venv/bin/activate
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to activate virtual environment"
    exit 1
fi
echo "Virtual environment activated!"
echo ""

# Install dependencies
echo "[4/5] Installing dependencies..."
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install dependencies"
    exit 1
fi
echo "Dependencies installed successfully!"
echo ""

# Check if .env file exists
if [ ! -f ".env" ]; then
    echo "[5/5] Setting up environment..."
    echo ""
    echo "WARNING: .env file not found!"
    echo ""
    echo "Please follow these steps:"
    echo "1. Go to https://ai.google.dev/"
    echo "2. Click 'Get API Key'"
    echo "3. Copy your API key"
    echo "4. Open .env file and paste your key"
    echo ""
    echo "Then run this script again."
    exit 1
else
    echo "[5/5] Environment file found"
fi
echo ""

# Start the application
echo "========================================"
echo "  Starting AI Resume Analyzer..."
echo "========================================"
echo ""
echo "Opening http://localhost:5000 in your browser..."
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

sleep 2

# Open browser (macOS)
if [[ "$OSTYPE" == "darwin"* ]]; then
    open http://localhost:5000
# Open browser (Linux)
elif command -v xdg-open &> /dev/null; then
    xdg-open http://localhost:5000
fi

python3 app.py
