@echo off
echo Voice Chat Assistant - Launcher
echo ================================

REM Check if virtual environment exists
if not exist "venv\Scripts\activate.bat" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies if needed
echo Checking dependencies...
pip install -r requirements.txt

REM Start the application
echo Starting Voice Chat Assistant...
python main.py

pause
