@echo off
rem Runs the autotests with Python and the pytest bundled in _vendor\. No setup needed.
rem Any arguments go straight to pytest, for example:
rem   test.bat 01-arrays-hashing\001-duplicate-integer
rem   test.bat -m "not large"
setlocal
cd /d "%~dp0"
where py >nul 2>nul && (
  py -3 run_tests.py %*
  exit /b
)
python run_tests.py %*
endlocal
