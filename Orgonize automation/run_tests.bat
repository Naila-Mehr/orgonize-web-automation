@echo off
REM Orgonize QA Framework Test Runner Script for Windows

setlocal enabledelayedexpansion

echo.
echo ================================================
echo Orgonize QA Automation Framework Test Runner
echo ================================================
echo.

set COMMAND=%1
if "%COMMAND%"=="" set COMMAND=help

REM Parse options
set HEADLESS=true
set PYTEST_OPTS=

:parse_args
if "%~2"=="" goto done_parsing
if "%~2"=="--headed" (
    set HEADLESS=false
)
if "%~2"=="--debug" (
    set PYTEST_OPTS=!PYTEST_OPTS! -v --tb=long -s
)
shift
goto parse_args

:done_parsing
set HEADLESS=%HEADLESS%

goto %COMMAND%

:help
echo.
echo Usage: run_tests.bat [COMMAND] [OPTIONS]
echo.
echo Commands:
echo   smoke              Run smoke tests
echo   regression         Run regression tests
echo   all                Run all tests
echo   report             Generate Allure report
echo   setup              Setup environment
echo   help               Show this help message
echo.
echo Options:
echo   --headed           Run tests in headed mode (show browser)
echo   --debug            Enable debug mode
echo.
echo Examples:
echo   run_tests.bat smoke
echo   run_tests.bat smoke --headed
echo   run_tests.bat all --debug
echo.
goto end

:setup
echo [*] Setting up environment...
if not exist "venv" (
    echo [*] Creating virtual environment...
    python -m venv venv
)
echo [*] Activating virtual environment...
call venv\Scripts\activate.bat
echo [*] Installing dependencies...
pip install -r requirements.txt > nul
echo [*] Installing Playwright browsers...
playwright install chromium > nul
echo [+] Environment setup complete!
goto end

:smoke
echo [*] Running smoke tests...
call venv\Scripts\activate.bat
pytest -m smoke -v %PYTEST_OPTS%
goto end

:regression
echo [*] Running regression tests...
call venv\Scripts\activate.bat
pytest -m regression -v %PYTEST_OPTS%
goto end

:all
echo [*] Running all tests...
call venv\Scripts\activate.bat
pytest -v %PYTEST_OPTS%
goto end

:report
echo [*] Generating Allure report...
call venv\Scripts\activate.bat
allure serve allure-results
goto end

:unknown
echo [-] Unknown command: %COMMAND%
goto help

:end
