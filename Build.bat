@echo off
setlocal EnableDelayedExpansion
title DragonRrr - build portable exe
cd /d "%~dp0"
set "PYEXE="
py -3 -c "import sys" >nul 2>nul && set "PYEXE=py -3"
if not defined PYEXE for %%P in (
 "%LOCALAPPDATA%\Programs\Python\Python313\python.exe"
 "%LOCALAPPDATA%\Programs\Python\Python312\python.exe"
 "%LOCALAPPDATA%\Programs\Python\Python311\python.exe"
) do if not defined PYEXE if exist %%P set "PYEXE=%%~P"
if not defined PYEXE set "PYEXE=python"
echo [..] interpreter !PYEXE!
if not exist "models\vosk-model-small-ru-0.22\am\final.mdl" (
  echo [..] model missing - downloading
  !PYEXE! get_model.py
)
!PYEXE! build_exe.py
echo.
pause