@echo off
setlocal
where py >nul 2>&1
if not errorlevel 1 goto use_py
where python >nul 2>&1
if errorlevel 1 (
  echo ERROR: Python 3 is required to run the installer. 1>&2
  exit /b 1
)
python "%~dp0scripts\install.py" %*
exit /b %errorlevel%
:use_py
py -3 "%~dp0scripts\install.py" %*
exit /b %errorlevel%
