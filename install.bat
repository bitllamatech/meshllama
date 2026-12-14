@echo off
title Python and Meshtastic Installer

set "PYTHON=%LocalAppData%\Programs\Python\Python312\python.exe"

if not exist "%PYTHON%" (
    winget install --id Python.Python.3.12 -e --scope user --accept-package-agreements --accept-source-agreements
)

if not exist "%PYTHON%" (
    echo ERROR: Python executable not found.
    pause
    exit /b 1
)

"%PYTHON%" --version

echo Installing Python libraries...
"%PYTHON%" -m pip install --upgrade pip
if errorlevel 1 goto error

"%PYTHON%" -m pip install --upgrade meshtastic pypubsub requests pyserial
if errorlevel 1 goto error

echo Installation finished successfully.
pause
exit /b 0

:error
echo Installation failed.
pause
exit /b 1