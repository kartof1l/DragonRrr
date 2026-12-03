@echo off
setlocal EnableDelayedExpansion
title Dragon Game Server
cd /d "%~dp0"

echo ========================================
echo   DRAGON GAME SERVER
echo ========================================
echo.

set "PYEXE="

rem 1) Windows py-launcher
py -3 -c "import sys" >nul 2>nul && set "PYEXE=py -3"

rem 2) python.org installs in user profile
if not defined PYEXE for %%P in (
  "%LOCALAPPDATA%\Programs\Python\Python313\python.exe"
  "%LOCALAPPDATA%\Programs\Python\Python312\python.exe"
  "%LOCALAPPDATA%\Programs\Python\Python311\python.exe"
  "%LOCALAPPDATA%\Programs\Python\Python310\python.exe"
  "%APPDATA%\Python\Python312\python.exe"
  "C:\Python313\python.exe"
  "C:\Python312\python.exe"
  "C:\Python311\python.exe"
) do if not defined PYEXE if exist %%P set "PYEXE=%%~P"

rem 3) any python in PATH except msys/cygwin/git
if not defined PYEXE for /f "delims=" %%I in ('where python 2^>nul') do if not defined PYEXE (
  echo %%I | findstr /i "msys cygwin Git" >nul || set "PYEXE=%%I"
)

rem 4) last resort
if not defined PYEXE set "PYEXE=python"

echo [OK] Interpreter: !PYEXE!
!PYEXE! --version
echo.

echo [..] Ensuring vosk + websockets...
!PYEXE! -m pip install --quiet --disable-pip-version-check vosk websockets
echo.

echo [..] Starting server...
echo.
!PYEXE! server.py
set RC=%errorlevel%

echo.
echo ========================================
echo   SERVER EXIT CODE: %RC%
echo   Log: %~dp0server.log
echo ========================================
pause