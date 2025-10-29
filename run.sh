#!/bin/bash
# Unix/Linux/Mac script to run the Flask API

echo "================================"
echo "2FA ATM PIN System API"
echo "================================"
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Virtual environment not found!"
    echo "Please run: python -m venv venv"
    echo "Then activate it and install requirements"
    exit 1
fi

# Activate virtual environment
source venv/bin/activate

# Check if .env exists
if [ ! -f ".env" ]; then
    echo ".env file not found!"
    echo "Please run: python setup.py"
    exit 1
fi

# Run the application
echo "Starting Flask API..."
echo ""
python app.py

