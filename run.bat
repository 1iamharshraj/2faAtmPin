@echo off
REM Windows batch script to run the Flask API

echo ================================
echo 2FA ATM PIN System API
echo ================================
echo.

REM Check if virtual environment exists
if not exist "venv\" (
    echo Virtual environment not found!
    echo Please run: python -m venv venv
    echo Then activate it and install requirements
    pause
    exit /b 1
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Check if .env exists
if not exist ".env" (
    echo .env file not found!
    echo Please run: python setup.py
    pause
    exit /b 1
)

REM Run the application
echo Starting Flask API...
echo.
python app.py

pause

