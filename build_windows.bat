@echo off
setlocal
cd /d "%~dp0"

where py >nul 2>nul
if not errorlevel 1 (
    set "PYTHON=py -3"
) else (
    set "PYTHON=python"
)

%PYTHON% --version
if errorlevel 1 (
    echo Python 3 is required only to build the executable.
    echo The finished UNOGame.exe does not need Python installed.
    pause
    exit /b 1
)

%PYTHON% -m pip install -r requirements.txt pyinstaller
if errorlevel 1 (
    echo Failed to install build dependencies.
    pause
    exit /b 1
)

%PYTHON% -m PyInstaller --clean --noconfirm --onefile --console --name UNOGame --specpath build ^
    --add-data "%CD%\game\views;game\views" ^
    --add-data "%CD%\static;static" ^
    --hidden-import config.settings ^
    --hidden-import config.urls ^
    --collect-submodules config ^
    --collect-submodules game ^
    --collect-submodules django ^
    launcher.py
if errorlevel 1 (
    echo Build failed.
    pause
    exit /b 1
)

echo.
echo Build complete: dist\UNOGame.exe
pause
