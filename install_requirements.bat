@echo off
echo ================================
echo Installing Requirements
echo ================================
echo.

REM Check if venv exists
if not exist "venv\" (
    echo Creating virtual environment...
    python -m venv venv
    echo.
)

echo Activating virtual environment...
call venv\Scripts\activate.bat

echo.
echo Upgrading pip...
python -m pip install --upgrade pip

echo.
echo Installing requirements...
echo This may take several minutes, especially for face_recognition...
echo.

pip install -r requirements.txt

echo.
if %ERRORLEVEL% EQU 0 (
    echo ================================
    echo ✓ Installation successful!
    echo ================================
    echo.
    echo Next steps:
    echo 1. Run: python setup.py
    echo 2. Then: python app.py
    echo.
) else (
    echo ================================
    echo ✗ Installation failed!
    echo ================================
    echo.
    echo Common issues:
    echo.
    echo 1. CMake not installed:
    echo    - Download from: https://cmake.org/download/
    echo    - Make sure to add to PATH during installation
    echo.
    echo 2. Visual Studio Build Tools not installed:
    echo    - Download from: https://visualstudio.microsoft.com/visual-cpp-build-tools/
    echo    - Install "Desktop development with C++"
    echo.
    echo 3. After installing CMake and Build Tools:
    echo    - Restart this terminal
    echo    - Run this script again: install_requirements.bat
    echo.
)

pause

