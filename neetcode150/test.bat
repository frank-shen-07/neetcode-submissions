@echo off
rem Runs the autotests with the venv in neetcode150\.venv, setting it up first if needed.
rem Any arguments go straight to pytest, for example:
rem   test.bat 01-arrays-hashing\001-duplicate-integer
rem   test.bat -m "not large"
setlocal
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  call setup.bat || exit /b 1
)
".venv\Scripts\python.exe" -m pytest %*
endlocal
