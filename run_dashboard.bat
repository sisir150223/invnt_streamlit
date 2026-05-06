@echo off
echo ============================================
echo  INVNT Event Intelligence Dashboard
echo ============================================
echo.

REM Try to find python
where python >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    set PYTHON=python
    goto :found
)

where python3 >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    set PYTHON=python3
    goto :found
)

echo ERROR: Python not found. Please install Python 3.10+
echo Download from https://python.org/downloads
echo Make sure to check "Add Python to PATH" during install.
pause
exit /b 1

:found
echo Found Python: %PYTHON%
%PYTHON% --version
echo.

echo Installing / verifying dependencies...
%PYTHON% -m pip install -r requirements.txt --quiet
if %ERRORLEVEL% NEQ 0 (
    echo ERROR: pip install failed.
    pause
    exit /b 1
)

echo.
echo Starting dashboard...
echo Open your browser at: http://localhost:8501
echo Press Ctrl+C to stop.
echo.
%PYTHON% -m streamlit run app.py
pause
