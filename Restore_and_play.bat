@echo off
setlocal
cd /d "%~dp0"
py -3 restore.py
if errorlevel 1 (
  echo.
  echo Restore failed - see message above.
  pause
  exit /b 1
)
echo.
echo Restored. Starting game...
timeout /t 1 /nobreak >nul
call Play.bat