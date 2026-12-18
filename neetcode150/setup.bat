@echo off
rem Builds a virtual environment in neetcode150\.venv and installs pytest into it.
rem Run it once: double-click it, or type  setup.bat  in this folder.
setlocal
cd /d "%~dp0"

set "PYTHON="
where py >nul 2>nul && py -3 -c "import sys; sys.exit(0 if sys.version_info >= (3, 8) else 1)" >nul 2>nul && set "PYTHON=py -3"
if not defined PYTHON (
  where python >nul 2>nul && python -c "import sys; sys.exit(0 if sys.version_info >= (3, 8) else 1)" >nul 2>nul && set "PYTHON=python"
)
if not defined PYTHON (
  echo Python 3.8 or newer is needed. Install it from https://www.python.org/downloads/ and run this again.
  exit /b 1
)

if not exist ".venv\Scripts\python.exe" (
  echo Creating .venv ...
  %PYTHON% -m venv .venv || exit /b 1
)

".venv\Scripts\python.exe" -m pip install --quiet --upgrade pip || exit /b 1
".venv\Scripts\python.exe" -m pip install --quiet -r requirements.txt || exit /b 1
rem Lets the venv's Python import nc_support from anywhere, so a solution.py can be run on its own.
".venv\Scripts\python.exe" -c "import os, sysconfig; open(os.path.join(sysconfig.get_paths()['purelib'], 'neetcode150.pth'), 'w').write(os.getcwd() + '\n')" || exit /b 1

echo.
echo Done. From this folder you can now run:
echo   test.bat                                          (every problem)
echo   test.bat 01-arrays-hashing\001-duplicate-integer  (one problem)
echo or activate the venv first with  .venv\Scripts\activate  and then use pytest
endlocal
