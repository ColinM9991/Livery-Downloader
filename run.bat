@echo off
setlocal enabledelayedexpansion

echo ========================================
echo Python Environment Setup and Build Script
echo ========================================
echo.

REM 1. Check if Python is installed (try python3 first, then python)
echo [1/6] Checking Python installation...

REM Try python3 first
python3 --version >nul 2>&1
if %errorlevel% equ 0 (
    set "PYTHON_CMD=python3"
    goto :python_verified
)

REM Try python
python --version >nul 2>&1
if %errorlevel% equ 0 (
    set "PYTHON_CMD=python"
    goto :python_verified
)

REM Neither found
echo ERROR: Python is not installed or not found in PATH.
echo Please install Python from https://www.python.org/downloads/
echo Make sure to add Python to your PATH during installation.
pause
exit /b 1

:python_verified
%PYTHON_CMD% --version
echo Python is installed successfully.
echo.

REM 2. Check if .venv directory exists
echo [2/6] Checking for existing virtual environment...
if exist ".venv" (
    echo Virtual environment '.venv' already exists.
    goto :activate_venv
) else (
    echo Virtual environment '.venv' not found.
)
echo.

REM 3. Create Python virtual environment
echo [3/6] Creating virtual environment '.venv'...
%PYTHON_CMD% -m venv .venv
if %errorlevel% neq 0 (
    echo ERROR: Failed to create virtual environment.
    echo Make sure you have the 'venv' module available.
    pause
    exit /b 1
)
echo Virtual environment created successfully.
echo.

:activate_venv
REM 4. Activate the virtual environment
echo [4/6] Activating virtual environment...
call .venv\Scripts\activate.bat
if %errorlevel% neq 0 (
    echo ERROR: Failed to activate virtual environment.
    pause
    exit /b 1
)
echo Virtual environment activated.
echo.

REM 5. Install pip requirements
echo [5/6] Installing requirements from requirements.txt...
if not exist "requirements.txt" (
    echo WARNING: requirements.txt file not found.
    echo Skipping pip install step.
) else (
    python -m pip install --upgrade pip
    python -m pip install -r requirements.txt
    if %errorlevel% neq 0 (
        echo ERROR: Failed to install requirements.
        pause
        exit /b 1
    )
    echo Requirements installed successfully.
)
echo.

REM 7. Run Python script
echo [6/6] Downloading liveries...
if not exist "src/main.py" (
    echo ERROR: main.py file not found in the src directory.
    pause
    exit /b 1
)

python src/main.py
if %errorlevel% neq 0 (
    echo ERROR: main.py script failed with exit code %errorlevel%.
    pause
    exit /b 1
)

echo.
echo ========================================
echo Download process completed successfully!
echo ========================================
pause