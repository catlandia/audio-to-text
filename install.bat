@echo off
REM Installation script for Audio to Text (Windows)

echo =========================================
echo Audio to Text - Installation Script
echo =========================================
echo.

REM Check Python installation
echo Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed
    echo Please install Python 3.8 or higher from python.org
    pause
    exit /b 1
)

python --version

REM Check FFmpeg
echo.
echo Checking FFmpeg installation...
ffmpeg -version >nul 2>&1
if errorlevel 1 (
    echo Warning: FFmpeg is not installed
    echo FFmpeg is required for audio processing
    echo.
    echo Download FFmpeg from: https://ffmpeg.org/download.html
    echo.
    set /p CONTINUE="Continue without FFmpeg? (y/n): "
    if /i not "%CONTINUE%"=="y" exit /b 1
) else (
    echo FFmpeg is installed
)

REM Create virtual environment
echo.
echo Creating virtual environment...
if not exist "venv" (
    python -m venv venv
    echo Virtual environment created
) else (
    echo Virtual environment already exists
)

REM Activate virtual environment
echo.
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Upgrade pip
echo.
echo Upgrading pip...
python -m pip install --upgrade pip

REM Install requirements
echo.
echo Installing Python dependencies...
echo This may take several minutes...
pip install -r requirements.txt

if errorlevel 1 (
    echo.
    echo Error: Failed to install dependencies
    pause
    exit /b 1
)

REM Create run script
echo.
echo Creating run script...
echo @echo off > run.bat
echo REM Run Audio to Text application >> run.bat
echo call venv\Scripts\activate.bat >> run.bat
echo python audio_to_text.py >> run.bat
echo pause >> run.bat

echo.
echo =========================================
echo Installation completed successfully!
echo =========================================
echo.
echo To run the application:
echo   run.bat
echo.
echo Or manually:
echo   venv\Scripts\activate.bat
echo   python audio_to_text.py
echo.
pause
