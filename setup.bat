@echo off
REM Word to PDF Converter - Setup Script for Windows
REM This script automates the installation process

echo ================================================
echo Word to PDF Converter - Setup
echo ================================================
echo.

REM Check Python installation
echo Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo X Python is not installed.
    echo Please install Python 3.7 or higher from https://python.org
    pause
    exit /b 1
)

for /f "tokens=2" %%i in ('python --version') do set PYTHON_VERSION=%%i
echo [OK] Found Python %PYTHON_VERSION%
echo.

REM Create virtual environment
echo Creating virtual environment...
if exist venv (
    echo [!] Virtual environment already exists. Skipping creation.
) else (
    python -m venv venv
    echo [OK] Virtual environment created
)
echo.

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat
echo [OK] Virtual environment activated
echo.

REM Upgrade pip
echo Upgrading pip...
python -m pip install --upgrade pip --quiet
echo [OK] pip upgraded
echo.

REM Install dependencies
echo Installing dependencies...
echo This may take a few minutes...
pip install -r requirements.txt --quiet

if errorlevel 1 (
    echo X Error installing dependencies
    pause
    exit /b 1
)
echo [OK] All dependencies installed successfully
echo.

REM Final message
echo ================================================
echo [OK] Setup Complete!
echo ================================================
echo.
echo To use the converter:
echo.
echo 1. Activate the virtual environment:
echo    venv\Scripts\activate
echo.
echo 2. Run the GUI:
echo    python gui.py
echo.
echo    OR
echo.
echo    Run the CLI:
echo    python cli.py your-document.docx
echo.
echo For more information, see README.md
echo.
pause
